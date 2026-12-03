# ComparisonMethod Enumeration

| ComparisonMethod Enumeration | Spotfire 15.1 API Reference |
| --- | --- |
Used to select a statistical method in the data relationships calculation.Namespace:[Spotfire.Dxp.Application.Calculations.DataRelationships](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
[SerializableAttribute] [PersistenceVersionAttribute(3, 0)] public enum ComparisonMethod
```

## Members

---

|   | Member name | Value | Description |
| --- | --- | --- | --- |
|   | Anova | 0 | Anova (numerical vs categorical) |
|   | ChiSquare | 1 | Chi-square (categorical vs categorical) |
|   | KruskalWallis | 2 | Kruskal-Wallis (sortable vs categorical) |
|   | LinearRegression | 3 | Linear regression (numerical vs numerical) |
|   | Spearman | 4 | Spearman R (numerical vs numerical) |
|   | LinearRegressionWithInterceptAndSlope | 5 | Linear regression (numerical vs numerical) with intercept and slope |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations.DataRelationships Namespace](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)