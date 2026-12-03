# PageableListSettings Class

| PageableListSettings Class | Spotfire 15.1 API Reference |
| --- | --- |
Provides settings and information used for creating an instance of[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.CollectionsPageableListSettingsNamespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public sealed class PageableListSettings
```

The PageableListSettings type exposes the following members.

## Constructors

---

|   | Name | Description |
| --- | --- | --- |
|   | [PageableListSettings](M_Spotfire_Dxp_Data_Collections_PageableListSettings__ctor.md) | Constructs a PageableListSettings object with the default settings. The defalut value for CanReplaceValue is false which means that memory compression is enabled during creation of the list to reduce memory footprint. |
Top
## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [CanReplaceValue](P_Spotfire_Dxp_Data_Collections_PageableListSettings_CanReplaceValue.md) | Gets or sets a value indicating if the list shall allow random writing of values or not. If true random writing is allowed but this will be less memory efficient. If false random writing is not allowed and this will enable automatic compression of the underlying data storage. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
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
[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)