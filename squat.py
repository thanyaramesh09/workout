import React from "react";
import WorkoutDetector from "../components/WorkoutDetector";

export default function Squat() {
  return (
    <WorkoutDetector
      exerciseName="Squat"
      targetAngle={90}
      upThreshold={160}
      downThreshold={100}
      feedbackMessages={{
        start: "Let's start squats! Keep your chest up!",
        down: "Go lower until your thighs are parallel!",
        up: "Stand tall! That’s one squat!",
      }}
    />
  );
}
