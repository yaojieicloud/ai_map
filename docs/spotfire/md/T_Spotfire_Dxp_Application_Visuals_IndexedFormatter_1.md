# IndexedFormatterT Class

| IndexedFormatterT Class | Spotfire 15.1 API Reference |
| --- | --- |
Represents several[DataFormatterBase](T_Spotfire_Dxp_Data_Formatters_DataFormatterBase.md)instances

            split up by a category or column.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsIndexedFormatterTNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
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
|   | Equals | Determines whether the specified object is equal to the current object.(Inherited fromObject.) |
|   | GetHashCode | Serves as the default hash function.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)