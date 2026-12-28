from rest_framework import viewsets, generics, permissions
from .models import Workspace, Client, Quote, Job
from .serializers import (
    RegisterSerializer, WorkspaceSerializer,
    ClientSerializer, QuoteSerializer, JobSerializer
)


from decimal import Decimal
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Workspace, Client, Quote, QuoteItem, Job
from .ai_service import parse_voice_to_quote


class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]


class WorkspaceViewSet(viewsets.ModelViewSet):
    serializer_class = WorkspaceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Workspace.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class ClientViewSet(viewsets.ModelViewSet):
    serializer_class = ClientSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Client.objects.filter(workspace__owner=self.request.user)


class QuoteViewSet(viewsets.ModelViewSet):
    serializer_class = QuoteSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Quote.objects.filter(workspace__owner=self.request.user)


class JobViewSet(viewsets.ModelViewSet):
    serializer_class = JobSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Job.objects.filter(workspace__owner=self.request.user)



class VoiceToQuoteView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        transcript = request.data.get('transcript')
        client_id = request.data.get('client_id')

        if not transcript or not client_id:
            return Response(
                {'error': 'transcript and client_id are required.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        workspace = Workspace.objects.filter(owner=request.user).first()
        client = Client.objects.filter(id=client_id, workspace=workspace).first()

        if not workspace or not client:
            return Response(
                {'error': 'Workspace or client not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        ai_data = parse_voice_to_quote(transcript)

        quote = Quote.objects.create(
            workspace=workspace,
            client=client,
            title=ai_data.get('title', 'New Tradie Quote'),
            status='draft'
        )

        subtotal = Decimal('0.00')
        for item in ai_data.get('items', []):
            qty = Decimal(str(item.get('quantity', 1)))
            price = Decimal(str(item.get('unit_price', 0)))
            QuoteItem.objects.create(
                quote=quote,
                description=item.get('description', 'Item'),
                item_type=item.get('item_type', 'labor'),
                quantity=qty,
                unit_price=price
            )
            subtotal += qty * price

        gst_rate = workspace.gst_rate / Decimal('100.00')
        gst_amount = (subtotal * gst_rate).quantize(Decimal('0.01'))
        total = subtotal + gst_amount

        quote.subtotal = subtotal
        quote.gst_amount = gst_amount
        quote.total = total
        quote.save()

        return Response(QuoteSerializer(quote).data, status=status.HTTP_201_CREATED)



class ApproveQuoteView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, pk):
        quote = Quote.objects.filter(id=pk, workspace__owner=request.user).first()
        if not quote:
            return Response({'error': 'Quote not found.'}, status=status.HTTP_404_NOT_FOUND)

        quote.status = 'approved'
        quote.save()

        job, created = Job.objects.get_or_create(
            workspace=quote.workspace,
            quote=quote,
            defaults={'status': 'scheduled'}
        )

        return Response({
            'message': 'Quote approved and job scheduled.',
            'job_id': job.id,
            'job_status': job.status
        })
