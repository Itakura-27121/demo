import AxiosInstance from "axios" ;

const apiClient = AxiosInstance.create({
  // APIのURI
  baseURL: "http://localhost:8000",
  // リクエストヘッダ
  headers: {
    "Content-type": "application/json",
  },
});

export default apiClient;