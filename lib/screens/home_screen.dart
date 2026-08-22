import 'dart:math';

import 'package:flutter/material.dart';

import '../data/product_repository.dart';
import '../models/product.dart';
import '../state/favorites_model.dart';
import '../widgets/product_card.dart';
import 'favorites_screen.dart';
import 'product_detail_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  static const routeName = '/';

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  static const _categories = ['Tümü', 'AI', 'Wearable', 'Home', 'Mobility'];

  late Future<List<Product>> _productsFuture;
  String _selectedCategory = 'Tümü';
  Product? _aiPick;

  @override
  void initState() {
    super.initState();
    _productsFuture = ProductRepository.loadProducts();
  }

  List<Product> _filtered(List<Product> products) {
    if (_selectedCategory == 'Tümü') return products;
    return products.where((p) => p.category == _selectedCategory).toList();
  }

  void _pickForMe(List<Product> pool) {
    if (pool.isEmpty) return;
    setState(() {
      _aiPick = pool[Random().nextInt(pool.length)];
    });
  }

  void _openDetail(Product product) {
    Navigator.of(context).pushNamed(
      ProductDetailScreen.routeName,
      arguments: product,
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: FutureBuilder<List<Product>>(
        future: _productsFuture,
        builder: (context, snapshot) {
          if (!snapshot.hasData) {
            return const Center(child: CircularProgressIndicator());
          }
          final products = snapshot.data!;
          final visible = _filtered(products);

          return CustomScrollView(
            slivers: [
              SliverAppBar(
                pinned: true,
                expandedHeight: 190,
                backgroundColor: const Color(0xFF14162E),
                foregroundColor: Colors.white,
                actions: [
                  ListenableBuilder(
                    listenable: FavoritesModel.instance,
                    builder: (context, _) => IconButton(
                      onPressed: () => Navigator.of(context).push(
                        MaterialPageRoute(
                          builder: (_) => FavoritesScreen(allProducts: products),
                          settings: RouteSettings(
                            name: FavoritesScreen.routeName,
                            arguments: products,
                          ),
                        ),
                      ),
                      icon: Badge(
                        label: Text('${FavoritesModel.instance.count}'),
                        isLabelVisible: FavoritesModel.instance.count > 0,
                        child: const Icon(Icons.favorite_rounded),
                      ),
                    ),
                  ),
                  const SizedBox(width: 8),
                ],
                flexibleSpace: FlexibleSpaceBar(
                  background: Container(
                    decoration: const BoxDecoration(
                      gradient: LinearGradient(
                        begin: Alignment.topLeft,
                        end: Alignment.bottomRight,
                        colors: [Color(0xFF14162E), Color(0xFF2C2460)],
                      ),
                    ),
                    padding: const EdgeInsets.fromLTRB(20, 60, 20, 16),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      mainAxisAlignment: MainAxisAlignment.end,
                      children: [
                        const Text(
                          'FUTUREBOX',
                          style: TextStyle(
                            color: Colors.white,
                            fontSize: 26,
                            fontWeight: FontWeight.w800,
                            letterSpacing: 1.5,
                          ),
                        ),
                        const SizedBox(height: 4),
                        Text(
                          '"Tomorrow, available today."',
                          style: TextStyle(
                            color: Colors.white.withValues(alpha: 0.7),
                            fontStyle: FontStyle.italic,
                            fontSize: 13,
                          ),
                        ),
                        const SizedBox(height: 10),
                        const Text(
                          '2035\'ten gelen teknolojileri keşfet.',
                          style: TextStyle(
                            color: Colors.white,
                            fontSize: 14,
                            fontWeight: FontWeight.w500,
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
              SliverToBoxAdapter(
                child: SizedBox(
                  height: 46,
                  child: ListView.separated(
                    padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                    scrollDirection: Axis.horizontal,
                    itemCount: _categories.length,
                    separatorBuilder: (_, _) => const SizedBox(width: 8),
                    itemBuilder: (context, index) {
                      final category = _categories[index];
                      final selected = category == _selectedCategory;
                      return ChoiceChip(
                        label: Text(category),
                        selected: selected,
                        onSelected: (_) => setState(() => _selectedCategory = category),
                      );
                    },
                  ),
                ),
              ),
              SliverToBoxAdapter(
                child: Padding(
                  padding: const EdgeInsets.fromLTRB(16, 4, 16, 4),
                  child: Container(
                    padding: const EdgeInsets.all(16),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(18),
                      gradient: const LinearGradient(
                        colors: [Color(0xFF2C2460), Color(0xFF4A2E7A)],
                      ),
                    ),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        const Text(
                          'Sana özel seçim 🤖',
                          style: TextStyle(
                            color: Colors.white,
                            fontWeight: FontWeight.w700,
                          ),
                        ),
                        const SizedBox(height: 4),
                        Text(
                          'Günlük hayatımı kolaylaştıracak bir teknoloji arıyorum.',
                          style: TextStyle(
                            color: Colors.white.withValues(alpha: 0.75),
                            fontSize: 12.5,
                          ),
                        ),
                        const SizedBox(height: 12),
                        if (_aiPick != null)
                          InkWell(
                            onTap: () => _openDetail(_aiPick!),
                            child: Row(
                              children: [
                                Text(
                                  '✨ Senin için: ${_aiPick!.name}',
                                  style: const TextStyle(
                                    color: Colors.white,
                                    fontWeight: FontWeight.w600,
                                  ),
                                ),
                                const SizedBox(width: 6),
                                const Icon(Icons.chevron_right_rounded, color: Colors.white, size: 18),
                              ],
                            ),
                          )
                        else
                          SizedBox(
                            height: 34,
                            child: ElevatedButton(
                              onPressed: () => _pickForMe(visible),
                              style: ElevatedButton.styleFrom(
                                backgroundColor: Colors.white,
                                foregroundColor: const Color(0xFF2C2460),
                                textStyle: const TextStyle(fontSize: 12.5, fontWeight: FontWeight.w700),
                              ),
                              child: const Text('Bana Öner'),
                            ),
                          ),
                      ],
                    ),
                  ),
                ),
              ),
              SliverPadding(
                padding: const EdgeInsets.all(16),
                sliver: SliverGrid(
                  gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                    crossAxisCount: 2,
                    mainAxisSpacing: 14,
                    crossAxisSpacing: 14,
                    childAspectRatio: 0.72,
                  ),
                  delegate: SliverChildBuilderDelegate(
                    (context, index) {
                      final product = visible[index];
                      return ProductCard(
                        product: product,
                        onTap: () => _openDetail(product),
                      );
                    },
                    childCount: visible.length,
                  ),
                ),
              ),
            ],
          );
        },
      ),
    );
  }
}
