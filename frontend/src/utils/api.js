import axios from 'axios';

const API_BASE_URL = '/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
});

export const uploadAndTranscribe = async (file) => {
  const formData = new FormData();
  formData.append('file', file);
  formData.append('generate_summary', true);

  const response = await api.post('/uploads/transcribe', formData, {
    headers: {
      'Content-Type': 'multipart/form-data',
    },
  });

  return response.data;
};

export const getTranscription = async (id) => {
  const response = await api.get(`/transcriptions/${id}`);
  return response.data;
};

export const listTranscriptions = async (skip = 0, limit = 20) => {
  const response = await api.get('/transcriptions', {
    params: { skip, limit },
  });
  return response.data;
};

export const updateTranscription = async (id, data) => {
  const response = await api.put(`/transcriptions/${id}`, data);
  return response.data;
};

export const deleteTranscription = async (id) => {
  const response = await api.delete(`/transcriptions/${id}`);
  return response.data;
};

export const downloadTranscript = async (id) => {
  const response = await api.get(`/export/${id}/transcript.txt`, {
    responseType: 'blob',
  });
  return response.data;
};

export const downloadSummary = async (id) => {
  const response = await api.get(`/export/${id}/summary.pdf`, {
    responseType: 'blob',
  });
  return response.data;
};

export default api;
