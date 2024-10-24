import AxiosInstance from "axios" ;
import { fetchAuthSession } from "aws-amplify/auth";
import Cognito from "@/cognito/cognito"

//idTokenを取得
const session = await fetchAuthSession();
const token = session?.tokens?.idToken?.toString();
const username = Cognito.getUserName();

const apiClient = AxiosInstance.create({
  // APIのURI
  baseURL: "https://hldxydmwv1.execute-api.ap-northeast-1.amazonaws.com/dev/",
  // リクエストヘッダ
  headers: {
    "Access-Control-Allow-Origin": "*",
    "Content-type": "application/json",
    "Authorization": token,
    "Username": username,
  },
});

export default apiClient;