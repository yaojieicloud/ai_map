# PreferenceObjectTValueChanged Event

| PreferenceObjectTValueChanged Event | TIBCO Spotfire 11.4 API Reference |
| --- | --- |
Occurs when the value of this object is changed.Namespace:[Spotfire.Dxp.Framework.Preferences](N_Spotfire_Dxp_Framework_Preferences.md)Assembly:Spotfire.Dxp.Framework (in Spotfire.Dxp.Framework.dll) Version: 51.0.16121.3915 (51.0.16121.3915)
## Syntax

---
C#
```csharp
public event EventHandler<PreferenceObjectValueChangedEventArgs<T>> ValueChanged
```

##### Value
Type:SystemEventHandler[PreferenceObjectValueChangedEventArgs](T_Spotfire_Dxp_Framework_Preferences_PreferenceObjectValueChangedEventArgs_1.md)[T](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)
## Remarks

---
The event is not raised when the internal state of the value object

            changes.
## Version Information

---

##### 
Supported in: 11.4, 11.3, 11.2, 11.1, 11.0, 10.10, 7.11
## See Also

---

##### Reference
[PreferenceObjectT Class](T_Spotfire_Dxp_Framework_Preferences_PreferenceObject_1.md)[Spotfire.Dxp.Framework.Preferences Namespace](N_Spotfire_Dxp_Framework_Preferences.md)