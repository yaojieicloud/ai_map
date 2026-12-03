# PreferenceObjectValueChangedEventArgsT Class

| PreferenceObjectValueChangedEventArgsT Class | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Event argument used when a preference objects value has changed.
## Inheritance Hierarchy

---
SystemObjectSystemEventArgsSpotfire.Dxp.Framework.PreferencesPreferenceObjectValueChangedEventArgsTNamespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public sealed class PreferenceObjectValueChangedEventArgs<T> : EventArgs
```

##### Type Parameters
TThe value type for the preference object.
The PreferenceObjectValueChangedEventArgsT type exposes the following members.

## Properties

---

|   | Name | Description |
| --- | --- | --- |
|   | [Id](P_Spotfire_Dxp_Framework_Preferences_PreferenceObjectValueChangedEventArgs_1_Id.md) | Gets the PreferenceObjectIdentifier of the preference object. |
|   | [NewValue](P_Spotfire_Dxp_Framework_Preferences_PreferenceObjectValueChangedEventArgs_1_NewValue.md) | Gets the new value of the PreferenceObjectT. |
|   | [OldValue](P_Spotfire_Dxp_Framework_Preferences_PreferenceObjectValueChangedEventArgs_1_OldValue.md) | Gets the old value of the PreferenceObjectT. |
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
[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)[PreferenceObjectTValueChanged](E_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1_ValueChanged.md)