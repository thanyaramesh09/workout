import React from "react";
import WorkoutDetector from "../components/WorkoutDetector";

export default function Plank() {
  return (
    <WorkoutDetector
      exerciseName="Plank"
      holdTime={30}
      feedbackMessages={{
        start: "Hold that plank! Keep your body straight!",
        good: "Nice form! Keep holding!",
        end: "Great job! You finished your plank!",
      }}
    />
  );
}
