<script setup lang="ts">
import { ref } from 'vue'
import ApiService from "@/services/ApiService"
import Cognito from "@/cognito/cognito"

let result = ref('No Result')
const username = ref(Cognito.getUserName())

function getAPI () {
  ApiService.getHello()
  .then((response: { data: { body: {message: any; }; }; }) => {
    this.result = response.data.body.message
    console.log(this.result)
  })
}

function getSession () {
  this.result = Cognito.getSession()
}

function getDeteils () {
  ApiService.getAllDetails()
  .then((response: { data: { status: any; }; }) => {
    this.result = response.data['details']
    console.log(response.data)
  })
}

/*
function getDeteils () {
  ApiService.getDetails(username.value)
  .then((response: { data: { status: any; }; }) => {
    this.result = response.data['details']
    console.log(response.data)
  })
}
*/

function postDeteil () {
  ApiService.postDetail(username.value)
  .then((response: { data: { status: any; }; }) => {
    this.result = response.data['obj_id']
    console.log(response.data)
  })
}
</script>

<template>
  <h2>{{ username }}</h2>
  <h3>ここに結果が表示されます → {{ result }}</h3>
  <button @click="getAPI()">Hello World!</button>
  <button @click="getSession()">Get Session</button>
  <button @click="getDeteils()">Get Details</button>
  <button @click="postDeteil()">Post Detail</button>
</template>

<style scoped>
</style>
