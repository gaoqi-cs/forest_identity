export type Detection = {
  label: 'fire' | 'smoke'
  confidence: number
  bbox: [number, number, number, number]
  area_ratio: number
}

export type FireEvent = {
  id: number
  created_at: string
  location_name: string
  latitude: number
  longitude: number
  risk_level: '高' | '中' | '低'
  status: '待复核' | '已确认' | '已排除'
  confidence: number
  detector: string
  fire_regions: number
  smoke_regions: number
  image_url: string
  annotated_url: string
  detections: Detection[]
}

export type Stats = {
  total: number
  pending: number
  confirmed: number
  high_risk: number
  latest_at: string | null
  detector_mode: string
}

