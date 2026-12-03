# CalculationResultsCalculationResultsIdentifiers Class

| CalculationResultsCalculationResultsIdentifiers Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Implement this to contain[CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md)objects to uniquely identify each result in this[CalculationResults](T_Spotfire_Dxp_Application_Calculations_CalculationResults.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.CalculationsCalculationResultsCalculationResultsIdentifiersNamespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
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
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)