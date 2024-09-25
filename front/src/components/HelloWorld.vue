<script setup lang="ts">
import { ref } from 'vue'
import ApiService from "@/services/ApiService"

interface Props {
 msg: string
}

let result = ref('No Result')
const apitUrl = 'http://localhost:8000/account/api/get/'

function getAPI () {
  ApiService.getHello()
  .then((response: { data: { status: any; }; }) => {
    console.log(response.data)
    console.log(this.result)
    this.result = response.data.status
    console.log(this.result)
  })
  /*
  this.$axios.get(apitUrl)
  .then((response: { data: { status: any; }; }) => {
    console.log(response.data);
    this.result = response.data.status
  })
    */
}


</script>

<template>
  <div class="greetings">
        <h3>
      You’ve successfully created a project with
      <a href="https://vitejs.dev/" target="_blank" rel="noopener">Vite</a> +
      <a href="https://vuejs.org/" target="_blank" rel="noopener">Vue 3</a>. What's next?
    </h3>
  </div>
  <h1 class="green">{{ msg }}</h1>
  <h2>ここに結果が表示されます → {{ result }}</h2>
  <button @click="getAPI()">クリック！</button>
</template>

<style scoped>
h1 {
  font-weight: 500;
  font-size: 2.6rem;
  position: relative;
  top: -10px;
}

h3 {
  font-size: 1.2rem;
}

.greetings h1,
.greetings h3 {
  text-align: center;
}

@media (min-width: 1024px) {
  .greetings h1,
  .greetings h3 {
    text-align: left;
  }
}
</style>
