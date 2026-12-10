import pathlib,codecs,json
p=pathlib.Path(r"E:\PCB_DESIGN\FlexPassport_GitHub_RevD_PUBLISH\engineering\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL\FlexPassport_RK3588_Master_RevE_8L_CONTROLLED_SOURCE_RECONSTRUCTION_TRIAL.kicad_pcb")
raw=p.read_bytes()
bom=raw.startswith(codecs.BOM_UTF8)
text=raw.decode("utf-8-sig")
mapping={
 "U1000":"/bf533520-2bf1-446f-a039-e659a25f54ba/c7543179-b96c-4741-8e3c-82003d8a3552",
 "U2200":"/4a27743c-9567-4c92-bd69-bddb515e0cb2/fc65512a-1a72-4058-a368-5f541869d42d",
 "U3800":"/5a67c147-c1ee-4279-b67d-2040a5d3a24f/2aa381a1-3b28-4f7d-a39f-b26f84e2a237",
 "U3801":"/5a67c147-c1ee-4279-b67d-2040a5d3a24f/eefcb55f-95d8-4c20-8ae6-22737c394c3e"
}
def extract_blocks(s, token):
 out=[]; i=0
 while True:
  j=s.find(token,i)
  if j<0: break
  depth=0; quoted=False; escaped=False; k=j
  while k<len(s):
   c=s[k]
   if quoted:
    if escaped: escaped=False
    elif c=="\\": escaped=True
    elif c=='"': quoted=False
   else:
    if c=='"': quoted=True
    elif c=='(': depth+=1
    elif c==')':
     depth-=1
     if depth==0:
      out.append((j,k+1,s[j:k+1]));i=k+1;break
   k+=1
  else: raise RuntimeError("Unbalanced footprint S-expression")
 return out
blocks=extract_blocks(text,'(footprint ')
edits=[]; report=[]
for ref,path in mapping.items():
 hits=[x for x in blocks if f'(property "Reference" "{ref}"' in x[2]]
 if len(hits)!=1: raise RuntimeError(f"{ref}: expected one footprint, found {len(hits)}")
 start,end,block=hits[0]
 if '(path "' in block: raise RuntimeError(f"{ref}: existing path unexpectedly present")
 marker='\n\t\t(duplicate_pad_numbers_are_jumpers'
 at=block.find(marker)
 if at<0: raise RuntimeError(f"{ref}: insertion marker not found")
 insert=f'\n\t\t(path "{path}")'
 newblock=block[:at]+insert+block[at:]
 edits.append((start,end,newblock))
 report.append({"reference":ref,"path":path,"footprint_block_unique":True})
for start,end,newblock in sorted(edits,reverse=True):
 text=text[:start]+newblock+text[end:]
p.write_bytes((codecs.BOM_UTF8 if bom else b"")+text.encode("utf-8"))
# Verify only four path fields were added and each is under its intended footprint.
verify=extract_blocks(text,'(footprint ')
for ref,path in mapping.items():
 hits=[x for x in verify if f'(property "Reference" "{ref}"' in x[2]]
 if len(hits)!=1 or f'(path "{path}")' not in hits[0][2]: raise RuntimeError("Post-write verification failed: "+ref)
out=p.parent/"_evidence"/"MASTER_CORE_ASSOCIATION_MINIMAL_PATCH.json"
out.write_text(json.dumps({"mapping_count":len(report),"mappings":report,"method":"minimal direct S-expression patch; no pcbnew SaveBoard","footprint_count":len(blocks)},indent=2),encoding="utf-8")
print(json.dumps({"patched":report,"footprint_count":len(blocks),"evidence":str(out)},indent=2))
