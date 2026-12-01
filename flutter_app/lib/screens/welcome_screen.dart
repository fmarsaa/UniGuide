import 'package:flutter/material.dart';
import '../theme/app_colors.dart';

/// Shown once to a student who has not yet set up a profile, between
/// sign-in and the grades form, so they know what the app does and what
/// they are about to be asked for.
class WelcomeScreen extends StatelessWidget {
  final String? firstName;
  final VoidCallback onGetStarted;
  final VoidCallback onSignOut;

  const WelcomeScreen({
    Key? key,
    required this.firstName,
    required this.onGetStarted,
    required this.onSignOut,
  }) : super(key: key);

  @override
  Widget build(BuildContext context) {
    final greeting = (firstName == null || firstName!.isEmpty) ? 'Hi there 👋' : 'Hi, $firstName 👋';

    return Scaffold(
      backgroundColor: AppColors.scaffoldBackground(context),
      body: SafeArea(
        child: Center(
          child: SingleChildScrollView(
            padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 32),
            child: ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 480),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Container(
                    padding: const EdgeInsets.all(14),
                    decoration: BoxDecoration(
                      color: AppColors.accentTeal.withValues(alpha: 0.12),
                      borderRadius: BorderRadius.circular(16),
                    ),
                    child: const Icon(Icons.school, size: 36, color: AppColors.accentTeal),
                  ),
                  const SizedBox(height: 24),
                  Text(
                    greeting,
                    style: TextStyle(
                      fontSize: 28,
                      fontWeight: FontWeight.bold,
                      color: AppColors.textPrimary(context),
                    ),
                  ),
                  const SizedBox(height: 10),
                  Text(
                    "Let's find degree programmes that fit your grades and what you enjoy.",
                    style: TextStyle(fontSize: 16, height: 1.4, color: AppColors.textSecondary(context)),
                  ),
                  const SizedBox(height: 28),
                  Text(
                    "Here's what we'll ask you",
                    style: TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.w600,
                      color: AppColors.textPrimary(context),
                    ),
                  ),
                  const SizedBox(height: 12),
                  const _StepTile(
                    number: 1,
                    icon: Icons.assignment_outlined,
                    title: 'Your KCSE grades',
                    subtitle: 'So we only suggest programmes you qualify for.',
                  ),
                  const _StepTile(
                    number: 2,
                    icon: Icons.favorite_border,
                    title: 'Your interests',
                    subtitle: 'Pick 2 or 3 areas you enjoy most.',
                  ),
                  const _StepTile(
                    number: 3,
                    icon: Icons.star_border,
                    title: 'Your strengths',
                    subtitle: 'Choose the 2 that describe you best.',
                  ),
                  const _StepTile(
                    number: 4,
                    icon: Icons.flag_outlined,
                    title: 'A career in mind (optional)',
                    subtitle: 'Not sure yet? That is fine, you can skip it.',
                  ),
                  const SizedBox(height: 8),
                  Row(
                    children: [
                      Icon(Icons.schedule, size: 16, color: AppColors.textSecondary(context)),
                      const SizedBox(width: 6),
                      Text(
                        'Takes about 3 minutes.',
                        style: TextStyle(fontSize: 14, color: AppColors.textSecondary(context)),
                      ),
                    ],
                  ),
                  const SizedBox(height: 32),
                  SizedBox(
                    width: double.infinity,
                    height: 52,
                    child: ElevatedButton(
                      onPressed: onGetStarted,
                      style: ElevatedButton.styleFrom(
                        backgroundColor: AppColors.accentTeal,
                        foregroundColor: Colors.white,
                        shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                        textStyle: const TextStyle(fontSize: 16, fontWeight: FontWeight.w600),
                      ),
                      child: const Text('Get started'),
                    ),
                  ),
                  const SizedBox(height: 8),
                  Center(
                    child: TextButton(
                      onPressed: onSignOut,
                      child: Text('Sign out', style: TextStyle(color: AppColors.textSecondary(context))),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class _StepTile extends StatelessWidget {
  final int number;
  final IconData icon;
  final String title;
  final String subtitle;

  const _StepTile({
    required this.number,
    required this.icon,
    required this.title,
    required this.subtitle,
  });

  @override
  Widget build(BuildContext context) {
    return Container(
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: AppColors.cardBackground(context),
        borderRadius: BorderRadius.circular(12),
        border: Border.all(color: AppColors.cardBorder(context)),
      ),
      child: Row(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          CircleAvatar(
            radius: 14,
            backgroundColor: AppColors.accentTeal,
            child: Text(
              '$number',
              style: const TextStyle(color: Colors.white, fontSize: 13, fontWeight: FontWeight.bold),
            ),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  title,
                  style: TextStyle(
                    fontSize: 15,
                    fontWeight: FontWeight.w600,
                    color: AppColors.textPrimary(context),
                  ),
                ),
                const SizedBox(height: 2),
                Text(
                  subtitle,
                  style: TextStyle(fontSize: 13, height: 1.3, color: AppColors.textSecondary(context)),
                ),
              ],
            ),
          ),
          Icon(icon, size: 20, color: AppColors.textSecondary(context)),
        ],
      ),
    );
  }
}
