import 'package:flutter_test/flutter_test.dart';
import 'package:ai_fridge_mobile/main.dart';

void main() {
  testWidgets('App renders initial home screen', (WidgetTester tester) async {
    await tester.pumpWidget(const AIFridgeApp());
    expect(find.text('AI Fridge Assistant'), findsOneWidget);
  });
}
