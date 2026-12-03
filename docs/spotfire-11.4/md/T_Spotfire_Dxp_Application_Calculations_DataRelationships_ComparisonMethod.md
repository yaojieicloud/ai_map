# ComparisonMethod Enumeration

| ComparisonMethod Enumeration | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Used to select a statistical method in the data relationships calculation.Namespace:[Spotfire.Dxp.Application.Calculations.DataRelationships](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations.DataRelationships Namespace](N_Spotfire_Dxp_Application_Calculations_DataRelationships.md)