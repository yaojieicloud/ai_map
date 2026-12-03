# IndexedFormatterT Class

| IndexedFormatterT Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents several[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)instances

            split up by a category or column.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsIndexedFormatterTNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class IndexedFormatter<T> where T : DataFormatterBase
```

##### Type Parameters
T
The IndexedFormatterT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Categories](P_Spotfire_Dxp_Application_Visuals_IndexedFormatter_1_Categories.md) | Gets all categories in this IndexedFormatterT, including the always present Empty. Empty is the same object as the non-indexed DataFormatterBase. |
|   | [ItemObject](P_Spotfire_Dxp_Application_Visuals_IndexedFormatter_1_Item_1.md) | Gets or sets the formatting for a category or column. |
|   | [ItemCategoryKey](P_Spotfire_Dxp_Application_Visuals_IndexedFormatter_1_Item.md) | Gets or sets the formatting for a category or column. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Clear](M_Spotfire_Dxp_Application_Visuals_IndexedFormatter_1_Clear.md) | Clears all values. |
|   | [Contains(Object)](M_Spotfire_Dxp_Application_Visuals_IndexedFormatter_1_Contains_1.md) | Determines whether this IndexedFormatterT contains a formatter for a specific category or column. |
|   | [Contains(CategoryKey)](M_Spotfire_Dxp_Application_Visuals_IndexedFormatter_1_Contains.md) | Determines whether this IndexedFormatterT contains a formatter for a specific category or column. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)