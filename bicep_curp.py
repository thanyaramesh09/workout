import React from "react";
import WorkoutDetector from "../components/WorkoutDetector";

export default function BicepCurl() {
  return (
    <WorkoutDetector
      exerciseName="Bicep Curl"
      upThreshold={160}
      downThreshold={70}
      feedbackMessages={{
        start: "Start bicep curls! Keep elbows tucked!",
        up: "Curl up fully!",
        down: "Lower slowly — control it!",
      }}
    />
  );
}
