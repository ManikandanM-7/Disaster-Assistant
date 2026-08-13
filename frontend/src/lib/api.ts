import axios from 'axios';

const api = axios.create({
  baseURL: 'http://localhost:8000',
  headers: { 'Content-Type': 'application/json' },
});

export interface ClassificationResult {
  disaster_type: string;
  confidence: number;
  severity: number;
  all_probabilities?: Record<string, number>;
}

export interface Recommendations {
  immediate_actions: string[];
  safety_tips: string[];
  emergency_contacts: string[];
  do_list: string[];
  dont_list: string[];
  summary: string;
}

export interface ClassifyResponse {
  classification: ClassificationResult;
  description: string;
  recommendations: Recommendations;
  evacuation_plan: string;
  gemini_available: boolean;
}

export interface DashboardData {
  stats: {
    total_disasters: number;
    avg_severity: number;
    total_casualties: number;
    avg_response_time: number;
    most_common_type: string;
    disaster_counts: Record<string, number>;
    severity_distribution: Record<number, number>;
  };
  charts_data: {
    disaster_frequency: { name: string; value: number }[];
    severity_distribution: { name: string; value: number }[];
    casualties_by_type: { name: string; casualties: number }[];
    economic_scatter: { type: string; casualties: number; economic_loss: number }[];
    monthly_trends: { month: string; count: number }[];
    response_time_stats: { name: string; min: number; q1: number; median: number; q3: number; max: number }[];
  };
}

export const classifyEmergency = async (description: string, location?: string): Promise<ClassifyResponse> => {
  const { data } = await api.post('/api/classify', { description, location });
  return data;
};

export const getDashboardData = async (): Promise<DashboardData> => {
  const { data } = await api.get('/api/dashboard');
  return data;
};
