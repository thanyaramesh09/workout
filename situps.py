import React from "react";
import WorkoutDetector from "../components/WorkoutDetector";

export default function Situp() {
  return (
    <WorkoutDetector
      exerciseName="Sit-up"
      upThreshold={160}
      downThreshold={90}
      feedbackMessages={{
        start: "Start sit-ups! Keep your feet grounded!",
        up: "Sit up straight!",
        down: "Lie back slowly!",
      }}
    />
  );
}
