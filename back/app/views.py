import os

from .forms import LoginForm, SignupForm, UserUpdateForm, MyPasswordChangeForm
from django.contrib.auth.views import LoginView, LogoutView, PasswordChangeView, PasswordChangeDoneView
from django.views import generic
from django.contrib.auth import get_user_model
from django.contrib.auth.models import User
from django.contrib.auth.mixins import UserPassesTestMixin
from django.shortcuts import redirect, resolve_url
from django.urls import reverse_lazy

from django.conf import settings
from django.http.response import HttpResponse
from rest_framework import status, viewsets, permissions
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Detail

from app.serializer import AccountSerializer, DetailSerializer


# 静的ファイルを返すView
def index(_):
    # render等でDjangoのtemplateとして処理すると「{{}}」がVue.jsに渡る前消えてしまう。
    # 良い解決方法が浮かばなかったので、static配下に置いたファイルをopenして投げることで回避。
    html = open(
        os.path.join(settings.STATIC_URL, "vue_grid.html")).read()
    return HttpResponse(html)

# RestAPIのviewsets
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = AccountSerializer
    # APIのフィルタで使えるフィールドを指定
    filter_fields = ("id", "username", 'email')

class GetTestAPI(APIView):
    permission_classes = (permissions.AllowAny,)

    def get(self, request, format=None):
        return Response(data={'status': 'Hello World!'}, status=status.HTTP_200_OK)

class DetailAPI(APIView):
    permission_classes = (permissions.AllowAny,)

    def get(self, request, *args, **kwargs):
        print('get request')
        if 'pk' in kwargs:
            username = kwargs['pk']
        else:
            username = None

        details = Detail.objects.filter(username=username)

        data = {
            'details': {}
        }

        for detail in details:
            data['details'][detail.id] = {
                'id': detail.id,
                'username': detail.username,
                'name': detail.detail_name,
                'price': detail.price,
                'created_at': detail.created_at,
            }        
        resStatus = status.HTTP_200_OK

        return Response(data=data, status=resStatus)

    def post(self, request, *args, **kwargs):
        print('post request')
        serializer_class = DetailSerializer

        if 'pk' in kwargs:
            if request.data['username'] != kwargs['pk']:
                return Response(data={'error': 'Invalid username in Request Data.'}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(data={'error': 'Invalid username in URL.'}, status=status.HTTP_400_BAD_REQUEST)
        
        obj_id = self.save_obj(request.data)

        return Response(data={'id': obj_id}, status=status.HTTP_200_OK)

    def save_obj(self, data)-> int:
        obj = Detail(
            username = data['username'],
            detail_name = data['detail_name'],
            price = data['price'],
            created_by = data['created_by'],
        )
        obj.save()
        return  obj.id


# トップページ
class TopView(generic.TemplateView):
    template_name = 'app/top.html'

# ログインページ
class Login(LoginView):
    form_class = LoginForm
    template_name = 'app/login.html'

# ログアウト
class Logout(LogoutView):
    template_name = 'app/logout_done.html'

# 自分しかアクセスできないようにするMixin（My Pageのため）
class OnlyYouMixin(UserPassesTestMixin):
    raise_exception = True

    def test_func(self):
        # 今ログインしてるユーザーのpkと、そのマイページのpkが同じなら許可
        user = self.request.user
        return user.pk == self.kwargs['pk']

# マイページ
class MyPage(OnlyYouMixin, generic.DetailView):
    model = User
    template_name = 'app/my_page.html'
    # モデル名小文字(user)でモデルインスタンスがテンプレートファイルに渡される

# サインアップ
class Signup(generic.CreateView):
    template_name = 'app/user_form.html'
    form_class =SignupForm

    def form_valid(self, form):
        user = form.save() # formの情報を保存
        return redirect('app:signup_done')

    # データ送信
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["process_name"] = "Sign up"
        return context

# サインアップ完了
class SignupDone(generic.TemplateView):
    template_name = 'app/signup_done.html'

# ユーザー登録情報の更新
class UserUpdate(OnlyYouMixin, generic.UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = 'app/user_form.html'

    def get_success_url(self):
        return resolve_url('app:my_page', pk=self.kwargs['pk'])

    # contextデータ作成
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["process_name"] = "Update"
        return context
    
# パスワード変更
class PasswordChange(PasswordChangeView):
    form_class = MyPasswordChangeForm
    success_url = reverse_lazy('app:password_change_done')
    template_name = 'app/user_form.html'

    # contextデータ作成
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["process_name"] = "Change Password"
        return context


# パスワード変更完了
class PasswordChangeDone(PasswordChangeDoneView):
    template_name = 'app/password_change_done.html'
