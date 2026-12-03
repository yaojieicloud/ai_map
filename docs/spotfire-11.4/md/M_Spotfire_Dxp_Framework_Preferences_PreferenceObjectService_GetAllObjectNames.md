# PreferenceObjectServiceGetAllObjectNames Method

| PreferenceObjectServiceGetAllObjectNames Method | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Gets the names of all preference objects for the Preference Class given

            byclassName, including the application default object.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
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
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)