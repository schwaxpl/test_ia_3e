from django.core.management.base import BaseCommand
from esport.models import Game, Player, News, Match
from django.utils import timezone
from datetime import timedelta


class Command(BaseCommand):
    help = 'Crée des données fictives pour le site Test Breakers'

    def handle(self, *args, **options):
        self.stdout.write('Création des données fictives...')

        # Supprimer les données existantes
        Match.objects.all().delete()
        News.objects.all().delete()
        Player.objects.all().delete()
        Game.objects.all().delete()

        # Créer les jeux
        fortnite = Game.objects.create(
            name='Fortnite',
            slug='fortnite',
            description='Battle Royale compétitif avec construction tactique',
            neon_color='#00f0ff',
            icon_class='fa-gamepad'
        )

        lol = Game.objects.create(
            name='League of Legends',
            slug='league-of-legends',
            description='MOBA stratégique 5v5',
            neon_color='#39ff14',
            icon_class='fa-chess'
        )

        valorant = Game.objects.create(
            name='Valorant',
            slug='valorant',
            description='FPS tactique avec agents aux capacités uniques',
            neon_color='#ff00ff',
            icon_class='fa-crosshairs'
        )

        self.stdout.write(self.style.SUCCESS('✓ Jeux créés'))

        # Joueurs Fortnite
        Player.objects.create(
            gamertag='ShadowStrike',
            real_name='Lucas Martin',
            role='captain',
            game=fortnite,
            bio='Capitaine de l\'équipe Fortnite. Champion national 2024, spécialiste des rotations et du game sense.'
        )
        Player.objects.create(
            gamertag='NovaBlast',
            real_name='Emma Dubois',
            role='player',
            game=fortnite,
            bio='Buildeuse agressive, excellente en combat rapproché. Top 100 EU en arène.'
        )
        Player.objects.create(
            gamertag='PhoenixRise',
            real_name='Thomas Leroy',
            role='player',
            game=fortnite,
            bio='Sniper d\'élite, connu pour ses éliminations longue distance. Ancien pro CS:GO.'
        )
        Player.objects.create(
            gamertag='CyberCoach_FN',
            real_name='Marc Rousseau',
            role='coach',
            game=fortnite,
            bio='Coach avec 5 ans d\'expérience. Ancien joueur pro, spécialisé en stratégie d\'équipe.'
        )

        # Joueurs League of Legends
        Player.objects.create(
            gamertag='NeonKnight',
            real_name='Alexandre Bernard',
            role='captain',
            game=lol,
            bio='Midlaner mécanique, capitaine de l\'équipe LoL. Challenger depuis 3 saisons.',
            avatar_url='https://ui-avatars.com/api/?name=NK&size=300&background=39ff14&color=0a0e27'
        )
        Player.objects.create(
            gamertag='DragonSlayerX',
            real_name='Léa Moreau',
            role='player',
            game=lol,
            bio='ADC carry, spécialiste des hypercarry. Connue pour ses pentakills en tournoi.'
        )
        Player.objects.create(
            gamertag='TankMaster',
            real_name='Pierre Lambert',
            role='player',
            game=lol,
            bio='Support tank, vision control expert. Le mur infranchissable de l\'équipe.'
        )
        Player.objects.create(
            gamertag='JungleHunter',
            real_name='Sarah Chen',
            role='player',
            game=lol,
            bio='Jungler agressif, maître du contrôle de map. Spécialiste Lee Sin et Elise.'
        )

        # Joueurs Valorant
        Player.objects.create(
            gamertag='GhostOp',
            real_name='Kevin Dupont',
            role='captain',
            game=valorant,
            bio='IGL et dueliste. Radiant top 500. Ancien semi-pro CS:GO avec 10 ans d\'expérience FPS.',
            avatar_url='https://ui-avatars.com/api/?name=GO&size=300&background=ff00ff&color=0a0e27'
        )
        Player.objects.create(
            gamertag='VortexAce',
            real_name='Julie Martinez',
            role='player',
            game=valorant,
            bio='Contrôleur expert, main Omen et Viper. Clutch queen avec 1.45 K/D ratio.'
        )
        Player.objects.create(
            gamertag='FlashBang',
            real_name='Antoine Petit',
            role='player',
            game=valorant,
            bio='Initiateur agressif, main Breach et Skye. Spécialiste des entrées de site.'
        )
        Player.objects.create(
            gamertag='SentinelWall',
            real_name='Sophie Laurent',
            role='substitute',
            game=valorant,
            bio='Sentinelle polyvalente, capable de jouer tous les agents de défense.'
        )

        self.stdout.write(self.style.SUCCESS('✓ Joueurs créés'))

        # Créer des actualités
        News.objects.create(
            title='Test Breakers remporte le championnat Fortnite !',
            content='Après une finale épique, l\'équipe Fortnite de Test Breakers décroche le titre de champion national ! ShadowStrike et son équipe ont dominé la compétition avec un gameplay stratégique exceptionnel. La finale s\'est jouée sur une victoire royale décisive avec 18 éliminations totales. Une performance qui prouve que Test Breakers est désormais une force majeure de la scène européenne.',
            game=fortnite,
            published_date=timezone.now() - timedelta(days=2),
            thumbnail='https://picsum.photos/seed/fortnite1/800/400'
        )

        News.objects.create(
            title='Nouveau roster League of Legends annoncé',
            content='Test Breakers est fier d\'annoncer son nouveau roster League of Legends pour la saison 2025. Avec l\'arrivée de DragonSlayerX en ADC et le retour de NeonKnight au mid, l\'équipe vise le top 3 de la division. Le synergy entre JungleHunter et TankMaster promet un bot lane imprenable. Les qualifications pour les playoffs débutent le mois prochain.',
            game=lol,
            published_date=timezone.now() - timedelta(days=5),
            thumbnail='https://picsum.photos/seed/lol1/800/400'
        )

        News.objects.create(
            title='Valorant : Qualification pour les Masters !',
            content='C\'est officiel ! L\'équipe Valorant de Test Breakers s\'est qualifiée pour les VCT Masters après une série de victoires impressionnantes. GhostOp et VortexAce ont porté l\'équipe vers la victoire avec des performances individuelles exceptionnelles. Le tournoi international se déroulera à Berlin le mois prochain. La communauté est en effervescence !',
            game=valorant,
            published_date=timezone.now() - timedelta(days=1),
            thumbnail='https://picsum.photos/seed/val1/800/400'
        )

        News.objects.create(
            title='Partenariat avec HyperX Gaming Gear',
            content='Test Breakers annonce un partenariat majeur avec HyperX ! Tous nos joueurs seront désormais équipés du matériel gaming de pointe HyperX : claviers, souris, casques et chaises gaming. Ce partenariat stratégique permettra à nos équipes de performer au meilleur niveau avec l\'équipement professionnel qu\'ils méritent.',
            game=None,
            published_date=timezone.now() - timedelta(days=7),
            thumbnail='https://picsum.photos/seed/sponsor1/800/400'
        )

        News.objects.create(
            title='Recrutement ouvert : Rejoignez Test Breakers',
            content='Test Breakers ouvre ses recrutements pour la saison 2025 ! Nous recherchons des talents sur Fortnite, LoL et Valorant. Si vous avez le niveau compétitif et l\'esprit d\'équipe, envoyez votre candidature avec vos replays et stats. Les tryouts auront lieu en janvier. C\'est peut-être votre chance de rejoindre une équipe professionnelle !',
            game=None,
            published_date=timezone.now() - timedelta(days=10),
            thumbnail='https://picsum.photos/seed/recruit1/800/400'
        )

        News.objects.create(
            title='Fortnite : Top 3 à la DreamHack',
            content='Belle performance de l\'équipe Fortnite à la DreamHack ! Après deux jours de compétition intense, Test Breakers termine sur le podium avec une 3ème place. PhoenixRise s\'est particulièrement illustré avec 47 éliminations sur l\'ensemble du tournoi. L\'équipe continue sa progression et vise la victoire au prochain major.',
            game=fortnite,
            published_date=timezone.now() - timedelta(days=15),
            thumbnail='https://picsum.photos/seed/fortnite2/800/400'
        )

        self.stdout.write(self.style.SUCCESS('✓ Actualités créées'))

        # Créer des matchs
        # Matchs Fortnite
        Match.objects.create(
            game=fortnite,
            opponent='Team Vortex',
            match_date=timezone.now() - timedelta(days=3),
            score_us=3,
            score_them=1,
            status='finished',
            tournament='Championnat National'
        )
        Match.objects.create(
            game=fortnite,
            opponent='Apex Legends',
            match_date=timezone.now() - timedelta(days=10),
            score_us=2,
            score_them=2,
            status='finished',
            tournament='ESL Pro League'
        )
        Match.objects.create(
            game=fortnite,
            opponent='Storm Gaming',
            match_date=timezone.now() + timedelta(days=5),
            status='upcoming',
            tournament='DreamHack Winter'
        )

        # Matchs LoL
        Match.objects.create(
            game=lol,
            opponent='Dark Knights',
            match_date=timezone.now() - timedelta(days=2),
            score_us=2,
            score_them=1,
            status='finished',
            tournament='LFL Division 2'
        )
        Match.objects.create(
            game=lol,
            opponent='Phoenix Esports',
            match_date=timezone.now() - timedelta(days=8),
            score_us=0,
            score_them=2,
            status='finished',
            tournament='LFL Division 2'
        )
        Match.objects.create(
            game=lol,
            opponent='Cyber Warriors',
            match_date=timezone.now() + timedelta(days=3),
            status='upcoming',
            tournament='LFL Division 2 Playoffs'
        )
        Match.objects.create(
            game=lol,
            opponent='Elite Squad',
            match_date=timezone.now() + timedelta(days=10),
            status='upcoming',
            tournament='LFL Division 2 Playoffs'
        )

        # Matchs Valorant
        Match.objects.create(
            game=valorant,
            opponent='Red Dragons',
            match_date=timezone.now() - timedelta(days=1),
            score_us=13,
            score_them=8,
            status='finished',
            tournament='VCT Challengers'
        )
        Match.objects.create(
            game=valorant,
            opponent='Thunder Strike',
            match_date=timezone.now() - timedelta(days=6),
            score_us=13,
            score_them=11,
            status='finished',
            tournament='VCT Challengers'
        )
        Match.objects.create(
            game=valorant,
            opponent='Shadow Ops',
            match_date=timezone.now() + timedelta(days=2),
            status='upcoming',
            tournament='VCT Masters Qualifiers'
        )
        Match.objects.create(
            game=valorant,
            opponent='Nova Esports',
            match_date=timezone.now() + timedelta(days=7),
            status='upcoming',
            tournament='VCT Masters'
        )

        self.stdout.write(self.style.SUCCESS('✓ Matchs créés'))
        self.stdout.write(self.style.SUCCESS('\n🎮 Données fictives créées avec succès !'))
        self.stdout.write(self.style.SUCCESS('   - 3 jeux'))
        self.stdout.write(self.style.SUCCESS('   - 12 joueurs'))
        self.stdout.write(self.style.SUCCESS('   - 6 actualités'))
        self.stdout.write(self.style.SUCCESS('   - 11 matchs'))
