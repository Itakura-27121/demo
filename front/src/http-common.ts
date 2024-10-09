import AxiosInstance from "axios" ;
import { fetchAuthSession } from "aws-amplify/auth";

//idTokenを取得
const session = await fetchAuthSession();
const token = session?.tokens?.idToken?.toString();

const apiClient = AxiosInstance.create({
  // APIのURI
  baseURL: "https://hldxydmwv1.execute-api.ap-northeast-1.amazonaws.com/dev/",
  // リクエストヘッダ
  headers: {
    "Content-type": "application/json",
    "Authorization": token,
  },
});

export default apiClient;