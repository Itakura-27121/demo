import './assets/main.css'

import { createApp } from 'vue'
import { createPinia } from 'pinia'
import { createStore } from 'vuex'

import App from './App.vue'
import router from './router'
import axios from 'axios'
import cognito from './cognito'
import config from './config'
import AmplifyVue from '@aws-amplify/ui-vue'

import { Amplify } from "aws-amplify"
import aws_exports from "./aws-exports"

import { CognitoUser, CognitoUserPool } from "amazon-cognito-identity-js"

Amplify.configure(aws_exports)


class Cognito {
    user_pool: CognitoUserPool
    user: CognitoUser | null
    username: string = ""
    fullname: string = ""
    email: string = ""
    sousa: string = ""
    login_shita: boolean = false

constructor() {
    this.user_pool = new CognitoUserPool({
      UserPoolId: config.UserPoolId,
      ClientId: config.ClientId,
      Storage: sessionStorage
    })
    this.user = this.user_pool.getCurrentUser()
  }

  set_user() {
    this.user = new CognitoUser({
      Username: this.username,
      Pool: this.user_pool,
      Storage: sessionStorage,
    })
  }

  get_attr() {
    this.user!.getUserAttributes((err, res) => {
      if (!err && res) {
        res.forEach((attr) => {
          if (attr.Name == "name") { this.fullname = attr.Value }
          else if (attr.Name == "email") { this.email = attr.Value }
        })
      }
      else { alert(err) }
    })
  }
}

const store = createStore({
    state: {
        cognito: new Cognito()
    }
})

const app = createApp(App)
app.use(store)
app.use(createPinia())
app.use(router)
app.use(AmplifyVue)

//app.config.productionTip = false
app.config.globalProperties.$axios = axios
app.config.globalProperties.$cognito = cognito

app.mount('#app')
