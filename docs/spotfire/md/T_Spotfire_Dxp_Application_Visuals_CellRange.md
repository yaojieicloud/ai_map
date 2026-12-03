# CellRange Structure

| CellRange Structure | Spotfire 15.1 API Reference |
| --- | --- |
Struct used to refer to a range of cells.Namespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public struct CellRange
```

The CellRange type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [CellRange(Int32, Int32)](M_Spotfire_Dxp_Application_Visuals_CellRange__ctor.md) | Constructor for a single cell. |
|   | [CellRange(Int32, Int32, Int32, Int32)](M_Spotfire_Dxp_Application_Visuals_CellRange__ctor_1.md) | Initializes a new instance of the CellRange struct. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [ColumnCount](P_Spotfire_Dxp_Application_Visuals_CellRange_ColumnCount.md) | Gets the number of columns in the range. |
|   | [Empty](P_Spotfire_Dxp_Application_Visuals_CellRange_Empty.md) | Creates an empty cell range. |
|   | [FirstColumnIndex](P_Spotfire_Dxp_Application_Visuals_CellRange_FirstColumnIndex.md) | Gets the first column index in the range. |
|   | [FirstRowIndex](P_Spotfire_Dxp_Application_Visuals_CellRange_FirstRowIndex.md) | Gets the first row index in the range. |
|   | [IsEmpty](P_Spotfire_Dxp_Application_Visuals_CellRange_IsEmpty.md) | Gets a value indicating if this is an empty range. |
|   | [LastColumnIndex](P_Spotfire_Dxp_Application_Visuals_CellRange_LastColumnIndex.md) | Gets the last column index in the range. |
|   | [LastRowIndex](P_Spotfire_Dxp_Application_Visuals_CellRange_LastRowIndex.md) | Gets the last row index in the range. |
|   | [RowCount](P_Spotfire_Dxp_Application_Visuals_CellRange_RowCount.md) | Gets the number of rows in the range. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [Contains](M_Spotfire_Dxp_Application_Visuals_CellRange_Contains.md) | Checks if a row index and a column index is within this range. |
|   | [Equals](M_Spotfire_Dxp_Application_Visuals_CellRange_Equals.md) | Indicates whether this instance and a specified object are equal.(OverridesValueTypeEquals(Object).) |
|   | [GetHashCode](M_Spotfire_Dxp_Application_Visuals_CellRange_GetHashCode.md) | Returns the hash code for this instance.(OverridesValueTypeGetHashCode.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | [ToString](M_Spotfire_Dxp_Application_Visuals_CellRange_ToString.md) | Returns the fully qualified type name of this instance.(OverridesValueTypeToString.) |
Top
## Operators

---

|   | Name | Description |
| --- | --- | --- |
|   | [Equality](M_Spotfire_Dxp_Application_Visuals_CellRange_op_Equality.md) | Compares two CellRange structures for equality. |
|   | [Inequality](M_Spotfire_Dxp_Application_Visuals_CellRange_op_Inequality.md) | Compares two CellRange structures for inequality. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Application.Visuals Namespace](N_Spotfire_Dxp_Application_Visuals.md)