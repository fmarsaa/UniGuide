import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:uniguide_mobile/models/student_profile.dart';
import 'package:uniguide_mobile/widgets/career_note_card.dart';

Future<void> _show(WidgetTester tester, CareerNoteLoader loader) async {
  await tester.pumpWidget(MaterialApp(
    home: Scaffold(body: SingleChildScrollView(child: CareerNoteCard(profile: StudentProfile(), loader: loader))),
  ));
  await tester.pumpAndSettle();
}

void main() {
  testWidgets('the card names the programme and the grade that is short', (tester) async {
    await _show(tester, (_) async => [
          {
            'career': 'Medical Doctor (Physician/Surgeon)',
            'programme': 'Bachelor of Medicine and Bachelor of Surgery (MBChB)',
            'reasons': ['English: asks for at least B, and your grade is D+'],
          }
        ]);
    expect(find.text('About the career you picked'), findsOneWidget);
    expect(find.text('Bachelor of Medicine and Bachelor of Surgery (MBChB)'), findsOneWidget);
    expect(find.textContaining('your grade is D+'), findsOneWidget);
  });

  testWidgets('a cutoff shortfall is shown with the subject-or-points explanation', (tester) async {
    await _show(tester, (_) async => [
          {
            'career': 'Medical Doctor (Physician/Surgeon)',
            'programme': 'Bachelor of Medicine and Bachelor of Surgery (MBChB)',
            'reasons': ['Cluster points: yours are 37.6, and the lowest latest cutoff is 45.0 (Jomo Kenyatta University (JKUAT)). Cutoffs change every year.'],
          }
        ]);
    expect(find.textContaining('a subject grade or your cluster points'), findsOneWidget);
    expect(find.textContaining('lowest latest cutoff is 45.0'), findsOneWidget);
  });

  testWidgets('nothing is shown when no programme is being held back', (tester) async {
    await _show(tester, (_) async => []);
    expect(find.text('About the career you picked'), findsNothing);
  });
}
