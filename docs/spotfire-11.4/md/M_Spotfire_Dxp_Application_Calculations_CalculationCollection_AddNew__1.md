# CalculationCollectionAddNewTCalculation Method

| CalculationCollectionAddNewTCalculation Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Adds a new instance of the given calculation type to this collection.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)AddNew Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)