import http from "@/http-common";

class ApiService {
  getHello(): Promise<any> {
    return http.get("/account/api/get/");
  }

  getDetails(username: string): Promise<any> {
    return http.get(`/account/api/details/${username}`);
  }

  postDetail(username: string): Promise<any> {
    const data = {
      'username': username,
      'detail_name': 'test_detail',
      'price': 1500,
      'created_by': username,
    }
    return http.post(`/account/api/details/${username}`, data);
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
