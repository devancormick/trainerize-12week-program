<?php

/**
 * Trainerize API Client
 *
 * Handles authenticated requests to the Trainerize API
 * for program creation, workout management, and client assignment.
 */

class TrainerizeClient
{
    private string $baseUrl = 'https://api.trainerize.com/v1';
    private string $apiKey;
    private string $trainerId;

    public function __construct(string $apiKey, string $trainerId)
    {
        $this->apiKey    = $apiKey;
        $this->trainerId = $trainerId;
    }

    /**
     * Make an authenticated HTTP request to the Trainerize API.
     */
    private function request(string $method, string $endpoint, array $data = []): array
    {
        $url = $this->baseUrl . $endpoint;

        $ch = curl_init();
        curl_setopt($ch, CURLOPT_URL, $url);
        curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
        curl_setopt($ch, CURLOPT_HTTPHEADER, [
            'Content-Type: application/json',
            'Authorization: Bearer ' . $this->apiKey,
            'X-Trainer-ID: ' . $this->trainerId,
        ]);

        if ($method === 'POST') {
            curl_setopt($ch, CURLOPT_POST, true);
            curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($data));
        } elseif ($method === 'PUT') {
            curl_setopt($ch, CURLOPT_CUSTOMREQUEST, 'PUT');
            curl_setopt($ch, CURLOPT_POSTFIELDS, json_encode($data));
        } elseif ($method === 'DELETE') {
            curl_setopt($ch, CURLOPT_CUSTOMREQUEST, 'DELETE');
        }

        $response = curl_exec($ch);
        $httpCode = curl_getinfo($ch, CURLINFO_HTTP_CODE);
        $error    = curl_error($ch);
        curl_close($ch);

        if ($error) {
            throw new RuntimeException("cURL error: $error");
        }

        $decoded = json_decode($response, true);

        if ($httpCode >= 400) {
            $message = $decoded['message'] ?? 'Unknown API error';
            throw new RuntimeException("API error $httpCode: $message");
        }

        return $decoded ?? [];
    }

    /**
     * Create a new program on Trainerize.
     */
    public function createProgram(string $name, string $description, int $durationWeeks): array
    {
        return $this->request('POST', '/programs', [
            'name'           => $name,
            'description'    => $description,
            'duration_weeks' => $durationWeeks,
            'trainer_id'     => $this->trainerId,
        ]);
    }

    /**
     * Add a workout week to a program.
     */
    public function addWeek(string $programId, int $weekNumber, string $theme): array
    {
        return $this->request('POST', "/programs/$programId/weeks", [
            'week_number' => $weekNumber,
            'theme'       => $theme,
        ]);
    }

    /**
     * Add a workout day to a week.
     */
    public function addWorkout(string $programId, int $weekNumber, array $workout): array
    {
        return $this->request('POST', "/programs/$programId/weeks/$weekNumber/workouts", [
            'name'      => $workout['name'],
            'day'       => $workout['day'],
            'exercises' => $workout['exercises'],
        ]);
    }

    /**
     * Assign a program to a client.
     */
    public function assignProgramToClient(string $programId, string $clientId, string $startDate): array
    {
        return $this->request('POST', "/clients/$clientId/programs", [
            'program_id' => $programId,
            'start_date' => $startDate,
        ]);
    }

    /**
     * List all programs for this trainer.
     */
    public function listPrograms(): array
    {
        return $this->request('GET', '/programs');
    }

    /**
     * Get a specific program by ID.
     */
    public function getProgram(string $programId): array
    {
        return $this->request('GET', "/programs/$programId");
    }

    /**
     * Delete a program by ID.
     */
    public function deleteProgram(string $programId): array
    {
        return $this->request('DELETE', "/programs/$programId");
    }
}
