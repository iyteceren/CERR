import 'dart:convert';

import 'package:flutter/services.dart' show rootBundle;

import '../models/product.dart';

class ProductRepository {
  static List<Product>? _cache;

  static Future<List<Product>> loadProducts() async {
    if (_cache != null) return _cache!;
    final raw = await rootBundle.loadString('assets/data/products.json');
    final decoded = jsonDecode(raw) as List<dynamic>;
    _cache = decoded
        .map((item) => Product.fromJson(item as Map<String, dynamic>))
        .toList();
    return _cache!;
  }
}
