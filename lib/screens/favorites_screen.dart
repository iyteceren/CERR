import 'package:flutter/material.dart';

import '../models/product.dart';
import '../state/favorites_model.dart';
import 'product_detail_screen.dart';

class FavoritesScreen extends StatelessWidget {
  const FavoritesScreen({super.key, required this.allProducts});

  static const routeName = '/favorites';

  final List<Product> allProducts;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text('Favorilerim')),
      body: ListenableBuilder(
        listenable: FavoritesModel.instance,
        builder: (context, _) {
          final favorites = FavoritesModel.instance.favoritesFrom(allProducts);
          if (favorites.isEmpty) {
            return Center(
              child: Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Icon(
                    Icons.favorite_border_rounded,
                    size: 64,
                    color: Theme.of(context).colorScheme.outline,
                  ),
                  const SizedBox(height: 16),
                  const Text(
                    'Henüz favori eklemediniz',
                    style: TextStyle(fontSize: 16, fontWeight: FontWeight.w600),
                  ),
                  const SizedBox(height: 6),
                  Text(
                    'Beğendiğin geleceğin ürünlerini kalbe dokunarak ekle.',
                    style: TextStyle(color: Theme.of(context).colorScheme.outline),
                  ),
                ],
              ),
            );
          }
          return ListView.separated(
            padding: const EdgeInsets.all(16),
            itemCount: favorites.length,
            separatorBuilder: (_, _) => const SizedBox(height: 10),
            itemBuilder: (context, index) {
              final product = favorites[index];
              return Material(
                color: Theme.of(context).colorScheme.surfaceContainerHighest,
                borderRadius: BorderRadius.circular(16),
                clipBehavior: Clip.antiAlias,
                child: ListTile(
                  onTap: () => Navigator.of(context).pushNamed(
                    ProductDetailScreen.routeName,
                    arguments: product,
                  ),
                  leading: ClipRRect(
                    borderRadius: BorderRadius.circular(10),
                    child: Image.asset(
                      product.image,
                      width: 52,
                      height: 52,
                      fit: BoxFit.cover,
                    ),
                  ),
                  title: Text(product.name, style: const TextStyle(fontWeight: FontWeight.w700)),
                  subtitle: Text('${product.category} · \$${product.price.toStringAsFixed(0)}'),
                  trailing: IconButton(
                    icon: const Icon(Icons.favorite_rounded, color: Colors.pink),
                    onPressed: () => FavoritesModel.instance.toggle(product),
                  ),
                ),
              );
            },
          );
        },
      ),
    );
  }
}
