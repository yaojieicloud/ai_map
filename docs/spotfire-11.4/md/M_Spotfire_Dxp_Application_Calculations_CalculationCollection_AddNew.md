# CalculationCollectionAddNew Method (TypeIdentifier)

| CalculationCollectionAddNew Method (TypeIdentifier) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new instance of the calculation identified bytypeIdto this collection.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)AddNew Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)