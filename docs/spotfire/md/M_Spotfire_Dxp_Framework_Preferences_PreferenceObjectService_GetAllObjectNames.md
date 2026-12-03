# PreferenceObjectServiceGetAllObjectNames Method

| PreferenceObjectServiceGetAllObjectNames Method | Spotfire 15.1 API Reference |
| --- | --- |
Gets the names of all preference objects for the Preference Class given

            byclassName, including the application default object.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public IList<string> GetAllObjectNames( string className )
```

##### Parameters
classNameType:SystemStringThe name of the preference class for which

            all object names will be returned.
##### Return Value
Type:IListStringA list of all object names for the Preference class given byclassName. If no objects are found, an empty list

            is returned.
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentException | IfclassNameisnullor empty. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)