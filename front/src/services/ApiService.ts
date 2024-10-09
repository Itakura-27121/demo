import http from "@/http-common";
import { HttpRequest } from "aws-sdk";

class ApiService {
  getHello(): Promise<any> {
    return http.get("/hello-world");
  }

  getAllDetails(): Promise<any> {
    return http.get(`/details/`);
  }

  getDetails(username: string): Promise<any> {
    return http.get(`/details/${username}`);
  }

  postDetail(username: string): Promise<any> {
    const data = {
      'username': username,
      'detail_name': 'test_detail',
      'price': 1500,
      'created_by': username,
    }
    return http.post(`/details/${username}`, data);
  }

  create(data: any): Promise<any> {
    return http.post("/api/books", data);
  }

  update(id: any, data: any): Promise<any> {
    return http.put(`/api/books/${id}`, data);
  }

  delete(id: any): Promise<any> {
    return http.delete(`/api/books/${id}`);
  }

  deleteAll(): Promise<any> {
    return http.delete(`/api/books`);
  }

  findByDescription(title: string): Promise<any> {
    return http.get(`/api/books?title=${title}`);
  }
}

export default new ApiService();
