from rest_framework import viewsets
from .models import User, Incident, Comment, Attachment, Team
from .serializers import UserSerializer, IncidentSerializer, CommentSerializer, AttachmentSerializer, TeamSerializer
from .permissions import IsAdminUser, IsTeamLeader, IsAssigneeOrReadOnly
from rest_framework.permissions import IsAuthenticated

class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAdminUser]

class TeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer
    permission_classes = [IsAdminUser]

class IncidentViewSet(viewsets.ModelViewSet):
    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer
    permission_classes = [IsAuthenticated, IsAssigneeOrReadOnly]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return Incident.objects.all()
        elif user.role == 'leader':
            return Incident.objects.filter(team=user.team)
        elif user.role == 'agent':
            return Incident.objects.filter(assignee=user)
        return Incident.objects.none()

class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]

class AttachmentViewSet(viewsets.ModelViewSet):
    queryset = Attachment.objects.all()
    serializer_class = AttachmentSerializer
    permission_classes = [IsAuthenticated]