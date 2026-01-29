<?php

/**
 * Program Uploader
 *
 * Reads program.json and exercises.json and uploads the full
 * 12-week program to Trainerize via the API client.
 */

require_once __DIR__ . '/trainerize_client.php';

$apiKey    = getenv('TRAINERIZE_API_KEY') ?: '';
$trainerId = getenv('TRAINERIZE_TRAINER_ID') ?: '';

if (!$apiKey || !$trainerId) {
    fwrite(STDERR, "Error: TRAINERIZE_API_KEY and TRAINERIZE_TRAINER_ID must be set.\n");
    exit(1);
}

$dataDir = __DIR__ . '/../data';

$programData  = json_decode(file_get_contents("$dataDir/program.json"), true);
$exerciseData = json_decode(file_get_contents("$dataDir/exercises.json"), true);

$exercises = [];
foreach ($exerciseData['exercises'] as $ex) {
    $exercises[$ex['id']] = $ex;
}

$client = new TrainerizeClient($apiKey, $trainerId);

$programMeta = $programData['program'];

echo "Creating program: {$programMeta['name']}\n";

$program = $client->createProgram(
    $programMeta['name'],
    $programMeta['description'],
    $programMeta['duration_weeks']
);

$programId = $program['id'] ?? null;
if (!$programId) {
    fwrite(STDERR, "Failed to create program — no ID returned.\n");
    exit(1);
}

echo "Program created with ID: $programId\n";

foreach ($programData['weeks'] as $weekData) {
    $weekNum = $weekData['week'];
    $theme   = $weekData['theme'];

    echo "  Adding Week $weekNum: $theme\n";
    $client->addWeek($programId, $weekNum, $theme);

    foreach ($weekData['workouts'] as $workout) {
        $enrichedExercises = [];
        foreach ($workout['exercises'] as $item) {
            $ex = $exercises[$item['exercise_id']] ?? [];
            $enrichedExercises[] = [
                'name'           => $ex['name'] ?? $item['exercise_id'],
                'sets'           => $item['sets'],
                'reps'           => $item['reps'],
                'rest'           => $item['rest'],
                'muscle_groups'  => $ex['muscle_groups'] ?? [],
                'equipment'      => $ex['equipment'] ?? '',
                'coaching_cues'  => $ex['coaching_cues'] ?? [],
                'video_url'      => $ex['video_url'] ?? '',
            ];
        }

        $workout['exercises'] = $enrichedExercises;

        echo "    Adding workout: {$workout['name']} ({$workout['day']})\n";
        $client->addWorkout($programId, $weekNum, $workout);
    }
}

echo "\nUpload complete. Program ID: $programId\n";
