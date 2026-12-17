/// API configuration for connecting the Flutter app to the FastAPI backend.
class ApiConfig {
  ApiConfig._();

  // Default localhost for iOS simulator/macOS; use 10.0.2.2 on Android emulator.
  static const String baseUrl = String.fromEnvironment(
    'API_BASE_URL',
    defaultValue: 'http://127.0.0.1:8000/api/v1',
  );
}
