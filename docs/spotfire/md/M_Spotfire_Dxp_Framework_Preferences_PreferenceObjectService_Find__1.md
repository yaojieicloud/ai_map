# PreferenceObjectServiceFindT Method

| PreferenceObjectServiceFindT Method | Spotfire 15.1 API Reference |
| --- | --- |
Finds the one and only[PreferenceObjectT](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)in the class 

            defined byclassNamethat has the same value asvalueand the id asobjectId. If

            no such object is not found, the first object in the class that has

            the same value as T will be returned even if it 

            doesn't have the same id asobjectId. If no object with 

            the same value as T is found, a default object

            defined for the class will be returned.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 72.0.22513.4690 (72.0.22513.4690)
## Syntax

---
C#
```csharp
public PreferenceObjectIdentifier Find<T>( string className, T value, PreferenceObjectIdentifier objectId )
```

##### Parameters
classNameType:SystemStringThe name of the preference class for which the object will be found.valueType:TThe value of the preference object to compare with.objectIdType:[Spotfire.Dxp.Framework.PreferencesPreferenceObjectIdentifier](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectIdentifier.md)The id of the preference object to compare with.
##### Type Parameters
TThe type of the preference value for this preference object.
##### Return Value
Type:[PreferenceObjectIdentifier](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectIdentifier.md)The preference object that match the class, value and id

            given byclassName,value,

            andobjectId. If no exact match is found, a best match

            is performed (see above).
## Exceptions

---

| Exception | Condition |
| --- | --- |
| ArgumentNullException | Ifvalue,classNameorobjectIdisnull. |
| ArgumentException | IfclassNameis an empty string, if the preference class is not defined, or if T is of wrong type. |

## Version Information

---

##### 
Supported in: 15.1, 15.0, 14.8, 14.7, 14.6, 14.5, 14.4, 14.3, 14.2, 14.1, 14.0, 12.5, 12.4, 12.3, 12.2, 12.1
## See Also

---

##### Reference
[PreferenceObjectService Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectService.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)