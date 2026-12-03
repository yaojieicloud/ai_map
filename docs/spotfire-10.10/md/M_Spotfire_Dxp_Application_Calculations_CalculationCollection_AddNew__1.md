# CalculationCollectionAddNewTCalculation Method

| CalculationCollectionAddNewTCalculation Method | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Adds a new instance of the given calculation type to this collection.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public TCalculation AddNew<TCalculation>() where TCalculation : Calculation
```

##### Type Parameters
TCalculation
##### Return Value
Type:TCalculationThe calculation object constructed and added to this

            collection.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| InvalidOperationException | If no[CalculationFactory](T_Spotfire_Dxp_Application_Calculations_CalculationFactory.md)forTCalculationis registered in theCalculationRegistry |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)AddNew Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)