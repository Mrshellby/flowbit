import { useEffect, useRef } from 'react'
import maplibregl from 'maplibre-gl'
export default function Map({ sites = [], anomalies = [] }){
  const ref = useRef<HTMLDivElement>(null)
  const mapRef = useRef<any>(null)
  useEffect(() => {
    if (!ref.current || mapRef.current) return
    const map = new maplibregl.Map({
      container: ref.current,
      style: 'https://demotiles.maplibre.org/style.json',
      center: [77.5946, 12.9716],
      zoom: 5
    })
    map.addControl(new maplibregl.NavigationControl(), 'top-right')
    mapRef.current = map
  }, [])
  useEffect(() => {
    const map = mapRef.current
    if (!map) return
    sites.forEach((s: any) => {
      const el = document.createElement('div')
      el.style.cssText='width:10px;height:10px;border-radius:50%;background:#333'
      new maplibregl.Marker(el).setLngLat([s.lon, s.lat]).setPopup(new maplibregl.Popup().setText(`${s.name} (${s.site_type})`)).addTo(map)
    })
    anomalies.forEach((a: any) => {
      const el = document.createElement('div')
      el.style.cssText=`width:10px;height:10px;border-radius:50%;background:${a.severity==='high'?'red':(a.severity==='med'?'orange':'yellow')}`
      new maplibregl.Marker(el).setLngLat([a.lon, a.lat]).setPopup(new maplibregl.Popup().setText(`${a.kind} (${a.severity})`)).addTo(map)
    })
  }, [sites, anomalies])
  return <div ref={ref} style={{height:'100%', width:'100%'}} />
}
