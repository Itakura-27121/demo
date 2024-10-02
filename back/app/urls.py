from django.urls import path, re_path, include
from rest_framework import routers
from .views import *


router = routers.DefaultRouter()
router.register('users', UserViewSet)

urlpatterns = [
    # account/api/users/
    re_path(r'^api/', include(router.urls)),
    # account/
    path('', TopView.as_view(), name='top'), # トップ TODO: 要チェック

    re_path(r'^api/get/', GetTestAPI.as_view()),

    path("api/details/<str:pk>", DetailAPI.as_view()),

    re_path(r'^users/', index, name='index'),

    re_path(r'^login/', Login.as_view(), name='login'), # ログイン
    re_path(r'^logout/', Logout.as_view(), name='logout'), # ログアウト
    re_path(r'^my_page/<int:pk>/', MyPage.as_view(), name='my_page'), # マイページ
    re_path(r'^signup/', Signup.as_view(), name='signup'), # サインアップ
    re_path(r'^signup_done/', SignupDone.as_view(), name='signup_done'), # サインアップ完了
    re_path(r'^user_update/<int:pk>', UserUpdate.as_view(), name='user_update'), # 登録情報の更新
    re_path(r'^password_change/', PasswordChange.as_view(), name='password_change'), # パスワード変更
    re_path(r'^password_change_done/', PasswordChangeDone.as_view(), name='password_change_done'), # パスワード変更完了
]
