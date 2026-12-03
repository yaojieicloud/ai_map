# CalculationSettingsCalculationDependencyIdentifiers Class

| CalculationSettingsCalculationDependencyIdentifiers Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Implement this to contain[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)objects to uniquely identify each result in this[CalculationSettings](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.CalculationsCalculationSettingsCalculationDependencyIdentifiersNamespace:[Spotfire.Dxp.Application.Calculations](N_Spotfire_Dxp_Application_Calculations.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public abstract class CalculationDependencyIdentifiers
```

The CalculationSettingsCalculationDependencyIdentifiers type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CalculationSettingsCalculationDependencyIdentifiers](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_CalculationDependencyIdentifiers__ctor.md) | Initializes a new instance of type CalculationSettingsCalculationDependencyIdentifiers. This constructor must never be used. Instead, use CreateIdentifier(String). |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CreateIdentifier](M_Spotfire_Dxp_Application_Calculations_CalculationSettings_CalculationDependencyIdentifiers_CreateIdentifier.md) | Use this to create a new CalculationDependencyIdentifier |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Remarks

---
Each[CalculationSettings](T_Spotfire_Dxp_Application_Calculations_CalculationSettings.md)implementation should have an implementation of this inner class. Each[CalculationResultsIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationResultsIdentifier.md)should have a unique string within the identifiers in this class. The pattern is very similar to the pattern for[DocumentNodePropertyNames](T_Spotfire_Dxp_Framework_DocumentModel_DocumentNode_PropertyNames.md). The[CalculationDependencyIdentifier](T_Spotfire_Dxp_Application_Calculations_CalculationDependencyIdentifier.md)is used to name 

             each dependency when adding them with one of the AddDependency overrides. They can then be used to get the dependencies to use as input 

             in the calculation step.
## Examples

---

```csharp
An implementation of this class could look like: public new abstract class CalculationDependencyIdentifiers : CalculationSettings.CalculationDependencyIdentifiers { internal static readonly CalculationDependencyIdentifier XColumns = CreateIdentifier("XColumns"); internal static readonly CalculationDependencyIdentifier YColumns = CreateIdentifier("YColumns"); internal static readonly CalculationDependencyIdentifier DataFilteringSelection = CreateIdentifier("DataFilteringSelection"); }
```

## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Calculations Namespace](N_Spotfire_Dxp_Application_Calculations.md)