# content/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('jobs/', views.JobListView.as_view(), name='job_list'),
    path('results/', views.ResultListView.as_view(), name='result_list'),
    path('admit-cards/', views.AdmitCardListView.as_view(), name='admit_card_list'),
    path('answer-keys/', views.AnswerKeyListView.as_view(), name='answer_key_list'),
    path('syllabus/', views.SyllabusListView.as_view(), name='syllabus_list'),
    path('board-results/', views.BoardExamResultListView.as_view(), name='board_results'),
    path('scholarships/', views.ScholarshipListView.as_view(), name='scholarships'),
    path('important-notifications/', views.ImportantNotificationListView.as_view(), name='important_notifications'),
    path('online-forms/', views.OnlineFormListView.as_view(), name='online_forms'),
    path('certificate-verification/', views.CertificateVerificationListView.as_view(), name='certificate_verification'),
    path('job/<int:pk>/', views.JobDetailView.as_view(), name='job_detail'),
    path('result/<int:pk>/', views.ResultDetailView.as_view(), name='result_detail'),
    path('admit-card/<int:pk>/', views.AdmitCardDetailView.as_view(), name='admit_card_detail'),
    path('syllabus/<int:pk>/', views.SyllabusDetailView.as_view(), name='syllabus_detail'),
    path('guides/', views.ArticleListView.as_view(), name='article_list'),
    path('guides/<slug:slug>/', views.ArticleDetailView.as_view(), name='article_detail'),
    path('faq/', views.faq_list, name='faq'),
    path('preparation/', views.preparation_index, name='preparation_index'),
    path('preparation/ssc/cgl-quant/', views.cgl_index, {'subject': 'quant'}, name='cgl_quant_index'),
    path('preparation/ssc/cgl-quant/daily-quiz/', views.cgl_daily, {'subject': 'quant'}, name='cgl_quant_daily'),
    path('preparation/ssc/cgl-quant/<slug:topic>/', views.cgl_topic, {'subject': 'quant'}, name='cgl_quant_topic'),
    path('preparation/ssc/cgl-reasoning/', views.cgl_index, {'subject': 'reasoning'}, name='cgl_reasoning_index'),
    path('preparation/ssc/cgl-reasoning/daily-quiz/', views.cgl_daily, {'subject': 'reasoning'}, name='cgl_reasoning_daily'),
    path('preparation/ssc/cgl-reasoning/<slug:topic>/', views.cgl_topic, {'subject': 'reasoning'}, name='cgl_reasoning_topic'),
    path('preparation/ssc/cgl-mock/', views.cgl_mock_index, name='cgl_mock_index'),
    path('preparation/ssc/cgl-mock/<slug:slug>/', views.cgl_mock_test, name='cgl_mock_test'),
    path('preparation/<slug:slug>/', views.preparation_hub, name='preparation_hub'),
    path('preparation/<slug:slug>/study-plan/', views.study_plan, name='study_plan'),
]