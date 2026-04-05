import React from "react";
import WorkoutDetector from "../components/WorkoutDetector";

export default function ShoulderPress() {
  return (
    <WorkoutDetector
      exerciseName="Shoulder Press"
      upThreshold={160}
      downThreshold={90}
      feedbackMessages={{
        start: "Start shoulder presses! Push straight up!",
        up: "Arms fully extended!",
        down: "Bring down slowly!",
      }}
    />
  );
}
