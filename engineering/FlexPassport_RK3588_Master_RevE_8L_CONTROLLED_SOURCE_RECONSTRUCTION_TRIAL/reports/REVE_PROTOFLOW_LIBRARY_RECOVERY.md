# Rockchip Reference Symbol Library Recovery — HOLD

The reference schematic hierarchy contains embedded symbol definitions under the custom library namespace Protoflow. Its sym-lib-table references Protoflow, but no original Protoflow.kicad_sym file was present in the supplied reference project or searched project/library locations.

An extraction attempt found 23 unique Protoflow symbol names across the 18 schematic files. Multiple names (including CAP_NP, SOC_RK3588 and RESISTOR) have conflicting embedded definitions between sheets. A single merged library would therefore require an unverified choice of symbol definition.

No merged Protoflow library was accepted or left in the project. The temporary generated file was removed. The source schematic files were not edited. The candidate ERC report remains unfiltered and shows the missing library warnings plus connectivity issues.

Evidence: _evidence/REVE_PROTOFLOW_LIBRARY_RECOVERY.json

Disposition: HOLD. Obtain the exact original Protoflow symbol library or a source project archive that includes it. Do not select one conflicting embedded definition automatically.
