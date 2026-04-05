import React from "react";
import WorkoutDetector from "../components/WorkoutDetector";

export default function SidePlank() {
  return (
    <WorkoutDetector
      exerciseName="Side Plank"
      holdTime={30}
      feedbackMessages={{
        start: "Start side plank! Keep your hips lifted!",
        good: "Stay strong! You’re doing great!",
        end: "Done! Excellent hold!",
      }}
    />
  );
}
