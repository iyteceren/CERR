import 'package:flutter/foundation.dart';

import '../models/product.dart';

class FavoritesModel extends ChangeNotifier {
  FavoritesModel._();
  static final FavoritesModel instance = FavoritesModel._();

  final Set<String> _favoriteIds = {};

  bool isFavorite(String productId) => _favoriteIds.contains(productId);

  int get count => _favoriteIds.length;

  void toggle(Product product) {
    if (_favoriteIds.contains(product.id)) {
      _favoriteIds.remove(product.id);
    } else {
      _favoriteIds.add(product.id);
    }
    notifyListeners();
  }

  List<Product> favoritesFrom(List<Product> allProducts) {
    return allProducts.where((p) => _favoriteIds.contains(p.id)).toList();
  }
}
