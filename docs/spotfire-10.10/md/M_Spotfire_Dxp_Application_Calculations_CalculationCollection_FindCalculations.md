# CalculationCollectionFindCalculations Method (TypeIdentifier)

| CalculationCollectionFindCalculations Method (TypeIdentifier) | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Finds all Calculations with[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)typeId.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public IEnumerable<Calculation> FindCalculations( TypeIdentifier typeId )
```

##### Parameters
typeIdType:[Spotfire.Dxp.Framework.DocumentModelTypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)The typeId to look for.
##### Return Value
Type:IEnumerable[Calculation](T_Spotfire_Dxp_Data_Calculation.md)All Calculations with[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)typeId
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | IftypeIdis null. |

## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)FindCalculations Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)