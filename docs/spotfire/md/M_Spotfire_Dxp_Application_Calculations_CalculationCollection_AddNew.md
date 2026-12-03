# CalculationCollectionAddNew Method (TypeIdentifier)

| CalculationCollectionAddNew Method (TypeIdentifier) | Spotfire 15.1 API Reference |
| --- | --- |
Adds a new instance of the calculation identified bytypeIdto this collection.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public Calculation AddNew( TypeIdentifier typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)for the[Calculation](T_Spotfire_Dxp_Data_Calculation.md)to add
##### Return Value
Type:[Calculation](T_Spotfire_Dxp_Data_Calculation.md)The calculation object constructed and added to this collection.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If no[CalculationFactory](T_Spotfire_Dxp_Application_Calculations_CalculationFactory.md)for TCalculation is registered in theCalculationRegistry |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)AddNew Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)