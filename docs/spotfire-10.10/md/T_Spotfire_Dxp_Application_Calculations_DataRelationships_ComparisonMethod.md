# ComparisonMethod Enumeration

| ComparisonMethod Enumeration | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Used to select a statistical method in the data relationships calculation.Namespace:[Spotfire.Dxp.Application.Calculations.DataRelationships](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations.DataRelationships Namespace](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)