# CalculationSettingsAddDependency Method (CalculationDependencyIdentifier, DataSelection)

| CalculationSettingsAddDependency Method (CalculationDependencyIdentifier, DataSelection) | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Creates a dependency on a dataselection identified byidentifier. If a dependency with that identifier

            already exists it will replace the old dependency with the new one.Namespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
protected void AddDependency( CalculationDependencyIdentifier identifier, DataSelection selection )
```

##### Parameters
identifierType:[Spotfire.Dxp.Application.CalculationsCalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)The[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)used to identify and ask for the columns.selectionType:[Spotfire.Dxp.DataDataSelection](T_Spotfire_Dxp_Data_DataSelection.md)The[DataSelection](T_Spotfire_Dxp_Data_DataSelection.md)to add a dependency on.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifidentifierand/orselectionis null. |

## Remarks

---
Note that a filtering selection will not cause automatic recalculation even if the updatebehavior is set to Calculate.

            The reason is that this might cause slow performance when filtering. It is recommmended to use Invalidate behavior instead.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[CalculationSettings Class](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)AddDependency Overload[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)