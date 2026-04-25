import axios from "axios";

const API = axios.create({
  baseURL: "http://127.0.0.1:8000",
});

export const sendMessage = (message) => {
  return API.post("/chat", { message });
};

export const saveForm = (data) => {
  return API.post("/save", data);
};