# PreferenceBase Class

| PreferenceBase Class | TIBCO Spotfire 10.10 API Reference |
| --- | --- |
Base class for Preference implementations.
## Inheritance Hierarchy

---
SystemObjectDedicatedThreadAccessibleSpotfire.Dxp.Framework.PreferencesPreferenceBase[Spotfire.Dxp.Application.ExtensionCustomPreference](T_Spotfire_Dxp_Application_Extension_CustomPreference.md)[Spotfire.Dxp.Application.UserPreferencesVisualizationPreferences](T_Spotfire_Dxp_Application_UserPreferences_VisualizationPreferences.md)Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 46.0.14903.4133 (46.0.14903.4133)
## Syntax

---
C#
```csharp
public abstract class PreferenceBase : DedicatedThreadAccessible
```

The PreferenceBase type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [IsEmpty](P_Spotfire_Dxp_Framework_Preferences_PreferenceBase_IsEmpty.md) | Gets a value indicating whether this preference object only contains default property values or not. |
Top
## Methods

---

|   | Name | Description |
| --- | --- | --- |
|   | [AddPreferenceT](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_AddPreference__1.md) | Call this method (in the constructor of your concrete preference class implementation) to add a new property to your preference class. |
|   | Equals | Determines whether the specified Object is equal to the current Object.(Inherited fromObject.) |
|   | Finalize | Allows an object to try to free resources and perform other cleanup operations before it is reclaimed by garbage collection.(Inherited fromObject.) |
|   | GetHashCode | Serves as a hash function for a particular type.(Inherited fromObject.) |
|   | GetType | Gets the Type of the current instance.(Inherited fromObject.) |
|   | MemberwiseClone | Creates a shallow copy of the current Object.(Inherited fromObject.) |
|   | [OnPropertyChanged](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_OnPropertyChanged.md) | Override this method to perform desired operations when a the value of a property has changed. |
|   | [Reset](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_Reset.md) | Resets all values that may explicitly have been given to the properties of this preference on a user level basis through a calls to Value. The effect of resetting a property is that when the Value of it is queried, either the group value or the default value will be returned. |
|   | [Save](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_Save.md) | Persists all changes to the properties of this preference object. |
|   | ToString | Returns a string that represents the current object.(Inherited fromObject.) |
|   | [UndoChanges](M_Spotfire_Dxp_Framework_Preferences_PreferenceBase_UndoChanges.md) | Undoes any changes that may have been to all of the properties of this preference, since it was last saved. |
Top
## Events

---

|   | Name | Description |
| --- | --- | --- |
|   | [PropertyChanged](E_Spotfire_Dxp_Framework_Preferences_PreferenceBase_PropertyChanged.md) | Occurs when one of the properties in this preference is changed. |
Top
## Version Information

---

##### 
Supported in: 10.10, 10.9, 10.8, 10.7, 10.6, 10.5, 10.4, 10.3, 10.2, 10.1, 10.0, 7.14, 7.13, 7.12, 7.11
## See Also

---

##### Reference
[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)[Spotfire.Dxp.Application.ExtensionCustomPreference](T_Spotfire_Dxp_Application_Extension_CustomPreference.md)