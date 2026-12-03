# CalculationResultsCalculationResultsIdentifiers Class

| CalculationResultsCalculationResultsIdentifiers Class | Spotfire 15.1 API Reference |
| --- | --- |
Implement this to contain[CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md)objects to uniquely identify each result in this[CalculationResults](T_Spotfire_Dxp_Application_Calculations_CalculationResults.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.CalculationsCalculationResultsCalculationResultsIdentifiersNamespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public abstract class CalculationResultsIdentifiers
```

The CalculationResultsCalculationResultsIdentifiers type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CalculationResultsCalculationResultsIdentifiers](M_Spotfire_Dxp_Application_Calculations_CalculationResults_CalculationResultsIdentifiers__ctor.md) | Initializes a new instance of type CalculationResultsCalculationResultsIdentifiers. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateIdentifier](M_Spotfire_Dxp_Application_Calculations_CalculationResults_CalculationResultsIdentifiers_CreateIdentifier.md) | Use this to create a CalculationResultsIdentifier. |
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Each[CalculationResults](T_Spotfire_Dxp_Application_Calculations_CalculationResults.md)implementation should have an implementation of this inner class. Each[CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md)should have a unique string within the identifiers in this class. The pattern is very similar to the pattern for[DocumentNodePropertyNames](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_PropertyNames.md). The[CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md)is used to name 

             each result when adding them to the[ResultAccumulator](T_Spotfire_Dxp_Application_Calculations_ResultAccumulator.md)and once the calculation is finished can be used to get the result.
## Examples

---

```csharp
An implementation of this class could look like: public new abstract class CalculationResultsIdentifiers : CalculationResults.CalculationResultsIdentifiers { public static readonly CalculationResultsIdentifier MySpecialColumn = CreateIdentifier("MySpecialColumn"); public static readonly CalculationResultsIdentifier MyLumpedTogetherColumns = CreateIdentifier("MyLumpedTogetherColumns"); public static readonly CalculationResultsIdentifier MyNewTable = CreateIdentifier("MyNewTable"); }
```

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)