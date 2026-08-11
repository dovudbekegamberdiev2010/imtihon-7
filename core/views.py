from django.shortcuts import render
from rest_framework.generics import CreateAPIView , ListCreateAPIView , RetrieveUpdateDestroyAPIView
from core.serializers import RegisterSerializer , RetseptSerializer
from core.models import Retsept
from rest_framework.permissions import IsAuthenticated , BasePermission
# Create your views here.


class IsOwner(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.egasi == request.user

class RegisterAPIView(CreateAPIView):
    serializer_class = RegisterSerializer


class RetseptListCreateAPIView(ListCreateAPIView):
    queryset = Retsept.objects.all()
    serializer_class = RetseptSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset =  super().get_queryset()
        queryset =  queryset.filter(egasi = self.request.user)

        qiyinlik_darajasi = self.request.query_params.get("qiyinlik_darajasi")

        max_vaqt = self.request.query_params.get("maksimal_vaqt")

        if qiyinlik_darajasi:
            queryset = queryset.filter(qiyinlik_darajasi= qiyinlik_darajasi)

        if max_vaqt:
            queryset = queryset.filter(pishirish_vaqti__lte = max_vaqt)


        return queryset

    def perform_create(self, serializer):
        return serializer.save(egasi = self.request.user)

class RetseptRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Retsept.objects.all()
    serializer_class = RetseptSerializer
    permission_classes = [IsAuthenticated , IsOwner]