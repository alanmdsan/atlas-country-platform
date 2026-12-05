export interface Country {
  code: string | null;
  external_id: string;
  name: string;
  official_name: string;
  capital: string[];
  region: string;
  subregion: string | null;
  population: number;
  area: number | null;
  flag: string | null;
}

export interface Pagination {
  total: number;
  page: number;
  limit: number;
  total_pages: number;
}
