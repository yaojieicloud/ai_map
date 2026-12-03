# CalculationCollectionAddNew Method (TypeIdentifier)

| CalculationCollectionAddNew Method (TypeIdentifier) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new instance of the calculation identified bytypeIdto this collection.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)AddNew Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)