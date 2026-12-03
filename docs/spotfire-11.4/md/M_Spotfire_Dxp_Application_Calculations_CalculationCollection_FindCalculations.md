# CalculationCollectionFindCalculations Method (TypeIdentifier)

| CalculationCollectionFindCalculations Method (TypeIdentifier) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Finds all Calculations with[TypeIdentifier](T_Spotfire_Dxp_Framework_DocumentModel_TypeIdentifier.md)typeId.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationCollection Class](T_Spotfire_Dxp_Application_Calculations_CalculationCollection.md)FindCalculations Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)