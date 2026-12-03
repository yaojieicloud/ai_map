# NameString Class

| NameString Class | Spotfire 15.1 API Reference |
| --- | --- |
Provides static utility methods for validating and creating strings 

            representing names.These methods should be used when creating names for elements in the 

            data manager, like a data table or a data column.
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.DataNameStringNamespace:[Spotfire.Dxp.Data](N_Spotfire_Dxp_Data.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public static class NameString
```

The NameString type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [MaxLength](P_Spotfire_Dxp_Data_NameString_MaxLength.md) | Gets the maximum length of a name string. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AreEquivalentNameStrings](M_Spotfire_Dxp_Data_NameString_AreEquivalentNameStrings.md) | Tests if two unnormalized strings represent the same name. |
|   | [AsNormalizedNameString](M_Spotfire_Dxp_Data_NameString_AsNormalizedNameString.md) | Normalizes a name string by trimming at both ends and converting to Unicode normal form C. |
|   | [CreateUniqueName](M_Spotfire_Dxp_Data_NameString_CreateUniqueName.md) | Makes a suggested name string unique within a collection by appending a suffix. Truncates the suggested name if it is too long for a name string, and normalizes the name. |
|   | [CreateUniqueNameCollection](M_Spotfire_Dxp_Data_NameString_CreateUniqueNameCollection.md) | Creates a collection of unique and normalized name strings from a given set of original names. |
|   | [IsValidName](M_Spotfire_Dxp_Data_NameString_IsValidName.md) | Checks if a string can be used as a valid name. |
|   | [IsValidUniqueName](M_Spotfire_Dxp_Data_NameString_IsValidUniqueName.md) | Checks if an input string can be used as a name. |
|   | [ValidateCustomPropertyName](M_Spotfire_Dxp_Data_NameString_ValidateCustomPropertyName.md) | Validates the name of a custom DataProperty. |
Top
## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[Spotfire.Dxp.Data Namespace](N_Spotfire_Dxp_Data.md)[Spotfire.Dxp.DataDataManager](T_Spotfire_Dxp_Data_DataManager.md)[Spotfire.Dxp.DataDataTable](T_Spotfire_Dxp_Data_DataTable.md)[Spotfire.Dxp.DataDataColumn](T_Spotfire_Dxp_Data_DataColumn.md)