import 'package:flutter/material.dart';

void main() {
  runApp(const AIFridgeApp());
}

class AIFridgeApp extends StatelessWidget {
  const AIFridgeApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'AI Fridge Assistant',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF1B8A5A)),
        useMaterial3: true,
      ),
      home: const _PlaceholderHomeScreen(),
    );
  }
}

class _PlaceholderHomeScreen extends StatelessWidget {
  const _PlaceholderHomeScreen();

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('AI Fridge Assistant')),
      body: const Center(
        child: Padding(
          padding: EdgeInsets.all(24),
          child: Text(
            'Mobile project initialized.\nWeek 4 will implement full screens and AI integration.',
            textAlign: TextAlign.center,
          ),
        ),
      ),
    );
  }
}
