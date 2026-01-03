import { browserVersion, isSafari } from "react-device-detect";
import { GlobeMethods } from "react-globe.gl";
import { Country } from "../lib/country";
import { computeArea, LatLng } from "spherical-geometry-js";

export function altitudeFunction(area: number) {
  // This function may seem arbitrary but I made it with a spreadsheet
  // and it made sense there.
  if (area >= 10) {
    return 1.5;
  }
  return 1 / (-2.55 * area + 26);
}

export function findCentre(country: Country) {
  const { bbox } = country;
  const [lng1, lat1] = bbox;
  return { lat: lat1, lng: lng1, altitude: 0.15};
}

export function turnGlobe(
  coords: {
    lat: number;
    lng: number;
    altitude?: number;
  },
  globeRef: React.MutableRefObject<GlobeMethods>,
  source?: string
) {
  const controls: any = globeRef.current.controls();
  controls.autoRotate = false;
  const currentAlt = globeRef.current.pointOfView().altitude;
  coords["altitude"] =
    source === "zoom" && "altitude" in coords
      ? coords["altitude"]
      : Math.max(currentAlt, 0.05);
  globeRef.current.pointOfView(coords, 250);
}

export const globeImg = (nightMode: boolean) => {
  const time = nightMode ? "night" : "day";
  if (isSafari && browserVersion < "14") {
    return `images/safari-14-earth-${time}.jpg`;
  } else {
    return `images/earth-${time}.webp`;
  }
};
