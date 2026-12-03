# PageableListSettings Class

| PageableListSettings Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Provides settings and information used for creating an instance of[PageableListT](T_Spotfire_Dxp_Data_Collections_PageableList_1.md).
## Inheritance Hierarchy

---
SystemObjectSpotfire.Dxp.Data.CollectionsPageableListSettingsNamespace:[Spotfire.Dxp.Data.Collections](N_Spotfire_Dxp_Data_Collections.md)Assembly:Spotfire.Dxp.Data (in Spotfire.Dxp.Data.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
Top
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Data.Collections Namespace](N_Spotfire_Dxp_Data_Collections.md)