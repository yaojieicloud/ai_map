# Insight Class

| Insight Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
A class representing an Insight.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.InsightsInsightNamespace:[Spotfire.Dxp.Application.Insights](N_Spotfire_Dxp_Application_Insights.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class Insight : IComparable
```

The Insight type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [Insight](M_Spotfire_Dxp_Application_Insights_Insight__ctor.md) | Initializes a new instance of the Insight class. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Id](P_Spotfire_Dxp_Application_Insights_Insight_Id.md) | Gets the Id |
|   | [IsValid](P_Spotfire_Dxp_Application_Insights_Insight_IsValid.md) | Returns true if the insight is valid. The base implementation only checks that all columns from GetColumns are attached. |
|   | [RankForType](P_Spotfire_Dxp_Application_Insights_Insight_RankForType.md) | Gets the rank of the type of insight. Used for sorting. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [CompareTo](M_Spotfire_Dxp_Application_Insights_Insight_CompareTo.md) | Compares the current instance with another object of the same type and returns an integer that indicates whether the current instance precedes, follows, or occurs in the same position in the sort order as the other object. |
|   | [CompareToCore](M_Spotfire_Dxp_Application_Insights_Insight_CompareToCore.md) | Compares two instances of the same type of insight. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | [GetColumns](M_Spotfire_Dxp_Application_Insights_Insight_GetColumns.md) | Gets the columns that the insight uses. |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [SameAs](M_Spotfire_Dxp_Application_Insights_Insight_SameAs.md) | Determines whether the specified objects are the same insight. |
|   | [ToString](M_Spotfire_Dxp_Application_Insights_Insight_ToString.md) | Returns a string that represents the current object.(OverridesObjectToString.) |
Top
## Version Information

---

##### 
Supported in: 10.2, 10.1, 10.0
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Insights Namespace](N_Spotfire_Dxp_Application_Insights.md)