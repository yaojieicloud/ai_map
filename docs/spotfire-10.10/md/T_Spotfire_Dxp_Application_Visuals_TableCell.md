# TableCell Class

| TableCell Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Represents a cell in a tabular visualization.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Application.VisualsTableCellNamespace:[Spotfire.Dxp.Application.Visuals](N_Spotfire_Dxp_Application_Visuals.md)Assembly:Spotfire.Dxp.Application (in Spotfire.Dxp.Application.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public sealed class TableCell
```

The TableCell type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [BackgroundColor](P_Spotfire_Dxp_Application_Visuals_TableCell_BackgroundColor.md) | Gets the color of the background. |
|   | [BorderColor](P_Spotfire_Dxp_Application_Visuals_TableCell_BorderColor.md) | Gets the border color. |
|   | [BorderStyle](P_Spotfire_Dxp_Application_Visuals_TableCell_BorderStyle.md) | Gets the border style. |
|   | [Bounds](P_Spotfire_Dxp_Application_Visuals_TableCell_Bounds.md) | Gets the bounds of the cell. The point (0,0) represents the upper left corner of whole layout. |
|   | [CanHaveImage](P_Spotfire_Dxp_Application_Visuals_TableCell_CanHaveImage.md) | Gets a value indicating whether this instance can have image. |
|   | [CellType](P_Spotfire_Dxp_Application_Visuals_TableCell_CellType.md) | Gets the type of a cell. |
|   | [ColumnIndex](P_Spotfire_Dxp_Application_Visuals_TableCell_ColumnIndex.md) | Gets the index of the column. |
|   | [DataValue](P_Spotfire_Dxp_Application_Visuals_TableCell_DataValue.md) | Gets the data value of this cell. Can be null. |
|   | [DataValueProperties](P_Spotfire_Dxp_Application_Visuals_TableCell_DataValueProperties.md) | Gets metadata for the data value of this cell. Can be null. |
|   | [Font](P_Spotfire_Dxp_Application_Visuals_TableCell_Font.md) | Gets the font used for text in the cell. |
|   | [HorizontalAlignment](P_Spotfire_Dxp_Application_Visuals_TableCell_HorizontalAlignment.md) | Gets the horizontal alignment of text in the cell. |
|   | [IsUpperLeftInRange](P_Spotfire_Dxp_Application_Visuals_TableCell_IsUpperLeftInRange.md) | Gets a value indicating whether this instance is upper left in range. This will always be true for cells that do not span over multiple columns or rows. |
|   | [Link](P_Spotfire_Dxp_Application_Visuals_TableCell_Link.md) | Gets a string representing a link url. If the cell does not have a link, this property returns String.Empty. |
|   | [Range](P_Spotfire_Dxp_Application_Visuals_TableCell_Range.md) | Gets the extent of the cell expressed as a CellRange |
|   | [RowIndex](P_Spotfire_Dxp_Application_Visuals_TableCell_RowIndex.md) | Gets the row index of the cell. |
|   | [Text](P_Spotfire_Dxp_Application_Visuals_TableCell_Text.md) | Gets the text. |
|   | [TextColor](P_Spotfire_Dxp_Application_Visuals_TableCell_TextColor.md) | Gets the text color. |
|   | [Tooltip](P_Spotfire_Dxp_Application_Visuals_TableCell_Tooltip.md) | Gets the tooltip for this cell. |
|   | [WordWrap](P_Spotfire_Dxp_Application_Visuals_TableCell_WordWrap.md) | Gets a value indicating whether cell text can be drawn on muliple lines or not. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | [GetImage](M_Spotfire_Dxp_Application_Visuals_TableCell_GetImage.md) | Gets the image displayed in the cell. This method returns a copy of the image. The caller is responsible for disposing the image when done with it. |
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